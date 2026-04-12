from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render
from cart.utils import add_cart_item, get_cart_items, remove_cart_item
from shop.models import ProduitPointure
from decimal import Decimal


def panier_detail(request):
    items, subtotal = get_cart_items(request)
    shipping = 0 if subtotal >= 80 or subtotal == 0 else 4.90
    shipping = Decimal("5.00")  # instead of 5.0
    total = subtotal + shipping
    return render(request, 'shop/panier.html', {
        'lignes': items,
        'subtotal': subtotal,
        'shipping': shipping,
        'total': total,
    })


def ajouter_au_panier(request):
    if request.method == 'POST':
        pointure_id = request.POST.get('pointure_id')
        quantite = int(request.POST.get('quantite', 1))
        variant = get_object_or_404(ProduitPointure, id=pointure_id, stock__gt=0)
        add_cart_item(request, variant.id, quantite)
        messages.success(request, 'Article ajouté au panier.')
    return redirect('cart:panier')


def supprimer_du_panier(request, variant_id):
    remove_cart_item(request, variant_id)
    messages.success(request, 'Article supprimé du panier.')
    return redirect('cart:panier')
