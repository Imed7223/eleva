from decimal import Decimal
from uuid import uuid4
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render
from cart.utils import clear_cart, get_cart_items
from .forms import CheckoutForm
from .models import Commande, LigneCommande


@login_required
def checkout(request):
    lignes, subtotal = get_cart_items(request)
    if not lignes:
        messages.warning(request, 'Votre panier est vide.')
        return redirect('cart:panier')

    shipping = Decimal('0.00') if subtotal >= Decimal('80.00') else Decimal('4.90')
    total = subtotal + shipping

    if request.method == 'POST':
        form = CheckoutForm(request.POST)
        if form.is_valid():
            adresse = form.save(commit=False)
            adresse.user = request.user
            adresse.save()

            commande = Commande.objects.create(
                user=request.user,
                numero=f'ELV-{uuid4().hex[:8].upper()}',
                adresse_livraison=adresse,
                sous_total=subtotal,
                frais_livraison=shipping,
                total=total,
                mode_paiement=form.cleaned_data['mode_paiement'],
                statut='paid',
            )

            for ligne in lignes:
                LigneCommande.objects.create(
                    commande=commande,
                    produit=ligne['produit'],
                    produit_pointure=ligne['variant'],
                    nom_produit=ligne['nom'],
                    pointure=ligne['pointure'],
                    quantite=ligne['quantite'],
                    prix_unitaire=ligne['prix'],
                )
                variant = ligne['variant']
                variant.stock = max(0, variant.stock - ligne['quantite'])
                variant.save()

            clear_cart(request)
            return redirect('orders:commande_confirmee', numero=commande.numero)
    else:
        form = CheckoutForm()

    return render(request, 'shop/checkout.html', {
        'form': form,
        'lignes': lignes,
        'subtotal': subtotal,
        'shipping': shipping,
        'total': total,
    })


@login_required
def commande_confirmee(request, numero):
    commande = Commande.objects.filter(numero=numero, user=request.user).prefetch_related('lignes').first()
    return render(request, 'shop/commande_confirmee.html', {'commande': commande})



def commandes_home(request):
    return render(request, 'orders/home.html')


@login_required
def suivi_commande(request):
    # Remplace par ta vraie logique orders plus tard
    orders = []  # Tes vraies commandes utilisateur
    return render(request, 'orders/suivi.html', {
        'orders': orders,
        'title': 'Suivi de commande'
    })


@login_required
def mes_commandes(request):
    commandes = Commande.objects.filter(user=request.user)

    return render(request, 'orders/mes_commandes.html', {
        'commandes': commandes
    })
