from cart.utils import get_cart_summary


def cart_context(request):
    return get_cart_summary(request)
