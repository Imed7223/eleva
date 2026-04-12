from django.urls import path
from . import views

app_name = 'orders'

urlpatterns = [
    path('', views.commandes_home, name='commandes_home'),  # 👈 AJOUT
    path('checkout/', views.checkout, name='checkout'),
    path('confirmation/<str:numero>/', views.commande_confirmee, name='commande_confirmee'),
    path('suivi/', views.suivi_commande, name='suivi'),
    path('mes-commandes/', views.mes_commandes, name='mes_commandes'),
]
