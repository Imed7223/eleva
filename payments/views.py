import json
import logging
from decimal import Decimal

import requests
import stripe

from django.conf import settings
from django.contrib import messages
from django.core.mail import EmailMultiAlternatives
from django.http import HttpResponse, JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.template.loader import render_to_string
from django.urls import reverse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_GET, require_POST

from orders.models import Commande, LigneCommande

logger = logging.getLogger(__name__)

stripe.api_key = settings.STRIPE_SECRET_KEY


def _paypal_base_url():
    return (
        "https://api-m.paypal.com"
        if getattr(settings, "PAYPAL_MODE", "sandbox") == "live"
        else "https://api-m.sandbox.paypal.com"
    )


def _commande_accessible(request, commande):
    session_numero = request.session.get("commande_numero")
    if request.user.is_authenticated and commande.utilisateur == request.user:
        return True
    return session_numero == commande.numero


def _get_paypal_access_token():
    url = f"{_paypal_base_url()}/v1/oauth2/token"
    response = requests.post(
        url,
        auth=(settings.PAYPAL_CLIENT_ID, settings.PAYPAL_CLIENT_SECRET),
        data={"grant_type": "client_credentials"},
        headers={"Accept": "application/json"},
        timeout=30,
    )
    response.raise_for_status()
    return response.json()["access_token"]


def _send_order_confirmation_email(commande):
    subject = f"Confirmation de votre commande {commande.numero}"
    from_email = settings.DEFAULT_FROM_EMAIL
    to = [commande.email]

    context = {
        "commande": commande,
        "site_url": settings.SITE_URL,
    }

    text_message = render_to_string("paiement/email_confirmation_txt.html", context)
    html_message = render_to_string("paiement/email_confirmation.html", context)

    email = EmailMultiAlternatives(
        subject=subject,
        body=text_message,
        from_email=from_email,
        to=to,
    )
    email.attach_alternative(html_message, "text/html")
    email.send(fail_silently=False)


def _mark_order_paid(commande, source=""):
    if commande.statut == "payee":
        return

    commande.statut = "payee"
    commande.save(update_fields=["statut", "updated_at"])
    _send_order_confirmation_email(commande)

    logger.info("Commande %s marquée payée via %s", commande.numero, source)


@csrf_exempt
@require_POST
def stripe_webhook(request):
    payload = request.body
    sig_header = request.META.get("HTTP_STRIPE_SIGNATURE")

    try:
        event = stripe.Webhook.construct_event(
            payload,
            sig_header,
            settings.STRIPE_WEBHOOK_SECRET,
        )
    except ValueError:
        return HttpResponse(status=400)
    except stripe.error.SignatureVerificationError:
        return HttpResponse(status=400)

    if event["type"] == "checkout.session.completed":
        session = event["data"]["object"]

        commande_id = session.get("metadata", {}).get("commande_id")

        if commande_id:
            try:
                commande = Commande.objects.get(id=commande_id)
                _mark_order_paid(commande, source="stripe_webhook")
            except Commande.DoesNotExist:
                logger.warning("Commande introuvable: %s", commande_id)

    return HttpResponse(status=200)


@require_GET
def stripe_checkout(request, numero):
    commande = get_object_or_404(Commande, numero=numero)

    if not _commande_accessible(request, commande):
        messages.error(request, "Accès refusé à cette commande.")
        return redirect("boutique:accueil")

    try:
        session = stripe.checkout.Session.create(
            payment_method_types=['card'],
            line_items=[
                {
                    'price_data': {
                        'currency': 'eur',
                        'product_data': {
                            'name': f'Commande {commande.numero}',
                        },
                        'unit_amount': int(Decimal(str(commande.total)) * 100),
                    },
                    'quantity': 1,
                }
            ],
            mode='payment',
            success_url=request.build_absolute_uri(
                reverse("paiement:paiement_success", args=[commande.numero])
            ),
            cancel_url=request.build_absolute_uri(
                reverse("paiement:paiement_erreur_commande", args=[commande.numero])
            ),
            metadata={
                "commande_id": str(commande.id)
            }
        )

        return redirect(session.url)

    except Exception as e:
        logger.exception("Erreur Stripe Checkout: %s", e)
        messages.error(request, "Erreur lors du paiement Stripe.")
        return redirect("paiement:paiement_erreur_commande", numero=commande.numero)


@require_GET
def paiement_success(request, numero):
    commande = get_object_or_404(Commande, numero=numero)

    if not _commande_accessible(request, commande):
        messages.error(request, "Accès refusé à cette commande.")
        return redirect("boutique:accueil")

    return redirect("boutique:commande_confirmee", numero=commande.numero)


@require_GET
def paiement_erreur(request, numero=None):
    commande = None
    if numero:
        commande = Commande.objects.filter(numero=numero).first()

    return render(
        request,
        "paiement/erreur.html",
        {
            "commande": commande,
        },
    )


@require_GET
def paypal_create_order(request, numero):
    commande = get_object_or_404(Commande, numero=numero)

    if not _commande_accessible(request, commande):
        messages.error(request, "Accès refusé.")
        return redirect("boutique:accueil")

    try:
        access_token = _get_paypal_access_token()

        url = f"{_paypal_base_url()}/v2/checkout/orders"
        payload = {
            "intent": "CAPTURE",
            "purchase_units": [
                {
                    "reference_id": commande.numero,
                    "custom_id": str(commande.id),
                    "amount": {
                        "currency_code": "EUR",
                        "value": f"{Decimal(str(commande.total)):.2f}",
                    },
                }
            ],
            "application_context": {
                "brand_name": "ELEVA",
                "landing_page": "LOGIN",
                "user_action": "PAY_NOW",
                "return_url": request.build_absolute_uri(
                    reverse("paiement:paypal_capture_order", args=[commande.numero])
                ),
                "cancel_url": request.build_absolute_uri(
                    reverse("paiement:paiement_erreur_commande", args=[commande.numero])
                ),
            },
        }

        response = requests.post(
            url,
            headers={
                "Content-Type": "application/json",
                "Authorization": f"Bearer {access_token}",
            },
            json=payload,
            timeout=30,
        )
        response.raise_for_status()
        order_data = response.json()

        commande.paypal_order_id = order_data["id"]
        commande.save(update_fields=["paypal_order_id", "updated_at"])

        approve_url = next(
            (
                link["href"]
                for link in order_data.get("links", [])
                if link.get("rel") == "approve"
            ),
            None,
        )

        if not approve_url:
            messages.error(request, "Impossible de démarrer le paiement PayPal.")
            return redirect("paiement:paiement_erreur_commande", numero=commande.numero)

        return redirect(approve_url)

    except Exception as exc:
        logger.exception("Erreur PayPal create order: %s", exc)
        messages.error(request, "Une erreur est survenue avec PayPal.")
        return redirect("paiement:paiement_erreur_commande", numero=commande.numero)


@require_GET
def paypal_capture(request, numero):
    commande = get_object_or_404(Commande, numero=numero)

    if not _commande_accessible(request, commande):
        messages.error(request, "Accès refusé à cette commande.")
        return redirect("boutique:accueil")

    token = request.GET.get("token")
    if not token:
        messages.error(request, "Token PayPal manquant.")
        return redirect("paiement:paiement_erreur_commande", numero=commande.numero)

    try:
        access_token = _get_paypal_access_token()
        url = f"{_paypal_base_url()}/v2/checkout/orders/{token}/capture"

        response = requests.post(
            url,
            headers={
                "Content-Type": "application/json",
                "Authorization": f"Bearer {access_token}",
            },
            timeout=30,
        )
        response.raise_for_status()
        capture_data = response.json()

        status_value = capture_data.get("status")
        if status_value == "COMPLETED":
            _mark_order_paid(commande, source="paypal_capture")
            return redirect("paiement:paiement_success", numero=commande.numero)

        logger.warning("Capture PayPal non complétée pour %s: %s", commande.numero, status_value)
        return redirect("paiement:paiement_erreur_commande", numero=commande.numero)

    except Exception as exc:
        logger.exception("Erreur capture PayPal: %s", exc)
        return redirect("paiement:paiement_erreur_commande", numero=commande.numero)
