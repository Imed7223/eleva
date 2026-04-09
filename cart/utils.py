from decimal import Decimal
from shop.models import ProduitPointure

CART_SESSION_ID = 'cart'


def get_cart(request):
    return request.session.setdefault(CART_SESSION_ID, {})


def save_cart(request, cart):
    request.session[CART_SESSION_ID] = cart
    request.session.modified = True


def add_cart_item(request, produit_pointure_id, quantite=1):
    cart = get_cart(request)
    key = str(produit_pointure_id)
    cart[key] = cart.get(key, 0) + int(quantite)
    save_cart(request, cart)


def remove_cart_item(request, produit_pointure_id):
    cart = get_cart(request)
    cart.pop(str(produit_pointure_id), None)
    save_cart(request, cart)


def clear_cart(request):
    request.session[CART_SESSION_ID] = {}
    request.session.modified = True


def get_cart_items(request):
    cart = get_cart(request)
    ids = [int(k) for k in cart.keys()]
    variants = ProduitPointure.objects.filter(id__in=ids).select_related('produit', 'pointure')
    items = []
    total = Decimal('0.00')

    for variant in variants:
        qty = cart.get(str(variant.id), 0)
        line_total = variant.produit.prix * qty
        total += line_total
        items.append({
            'id': variant.id,
            'produit_id': variant.produit.id,
            'slug': variant.produit.slug,
            'nom': variant.produit.nom,
            'emoji': variant.produit.emoji_placeholder,
            'pointure': variant.pointure.valeur,
            'quantite': qty,
            'prix': variant.produit.prix,
            'line_total': line_total,
            'produit': variant.produit,
            'variant': variant,
        })
    return items, total


def get_cart_summary(request):
    items, total = get_cart_items(request)
    count = sum(item['quantite'] for item in items)
    livraison = Decimal('0.00') if total >= Decimal('80.00') or total == 0 else Decimal('4.90')
    grand_total = total + livraison
    return {
        'cart_items_global': items,
        'cart_count': count,
        'cart_subtotal': total,
        'cart_shipping': livraison,
        'cart_total': grand_total,
    }
