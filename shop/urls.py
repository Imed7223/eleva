from django.urls import path
from . import views

app_name = 'shop'
urlpatterns = [
    path('', views.accueil, name='accueil'),
    path('catalogue/', views.catalogue, name='catalogue'),
    path('produit/<slug:slug>/', views.produit_detail, name='produit_detail'),
    path('guide-tailles/', views.guide_tailles, name='guide_tailles'),
]
