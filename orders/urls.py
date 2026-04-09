from django.urls import path
from . import views

app_name = 'orders'
urlpatterns = [
    path('checkout/', views.checkout, name='checkout'),
    path('confirmation/<str:numero>/', views.commande_confirmee, name='commande_confirmee'),
    path('suivi/', views.suivi_commande, name='suivi'),
]
