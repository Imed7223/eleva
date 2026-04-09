from django.urls import path
from . import views

app_name = 'cart'
urlpatterns = [
    path('', views.panier_detail, name='panier'),
    path('ajouter/', views.ajouter_au_panier, name='ajouter'),
    path('supprimer/<int:variant_id>/', views.supprimer_du_panier, name='supprimer'),
]
