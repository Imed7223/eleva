from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from orders.models import Commande


@login_required
def mon_compte(request):
    commandes = Commande.objects.filter(user=request.user)[:10]
    return render(request, 'shop/mon_compte.html', {'commandes': commandes})
