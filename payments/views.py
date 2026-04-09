import stripe
from django.conf import settings
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from django.shortcuts import redirect, render
from django.urls import reverse
from cart.utils import get_cart_items


stripe.api_key = settings.STRIPE_SECRET_KEY


@login_required
def paiement_test(request):
    return HttpResponse('Module paiement à brancher sur Stripe/PayPal.')


@login_required
def create_checkout_session(request):
    lignes, subtotal = get_cart_items(request)
    if not lignes:
        return redirect('cart:panier')

    shipping = 0 if subtotal >= 80 else 4.90
    line_items = []

    for ligne in lignes:
        line_items.append({
            'price_data': {
                'currency': 'eur',
                'product_data': {
                    'name': f"{ligne['nom']} - Pointure {ligne['pointure']}",
                },
                'unit_amount': int(float(ligne['prix']) * 100),
            },
            'quantity': ligne['quantite'],
        })

    if shipping > 0:
        line_items.append({
            'price_data': {
                'currency': 'eur',
                'product_data': {'name': 'Frais de livraison'},
                'unit_amount': int(shipping * 100),
            },
            'quantity': 1,
        })

    domain = request.build_absolute_uri('/')[:-1]
    session = stripe.checkout.Session.create(
        payment_method_types=['card'],
        mode='payment',
        line_items=line_items,
        success_url=domain + reverse('payments:success') + '?session_id={CHECKOUT_SESSION_ID}',
        cancel_url=domain + reverse('payments:cancel'),
        customer_email=request.user.email or None,
        metadata={'user_id': request.user.id},
    )
    return redirect(session.url, code=303)


@login_required
def stripe_success(request):
    return render(request, 'payments/success.html')


@login_required
def stripe_cancel(request):
    return render(request, 'payments/cancel.html')


def stripe_webhook(request):
    payload = request.body
    sig_header = request.META.get('HTTP_STRIPE_SIGNATURE')
    endpoint_secret = settings.STRIPE_WEBHOOK_SECRET

    if not endpoint_secret:
        return HttpResponse(status=200)

    try:
        stripe.Webhook.construct_event(payload, sig_header, endpoint_secret)
    except Exception:
        return HttpResponse(status=400)

    return HttpResponse(status=200)
