from django.urls import path
from . import views

app_name = "paiement"

urlpatterns = [
    path("stripe/<str:numero>/", views.stripe_checkout, name="stripe_checkout"),
    path("stripe/webhook/", views.stripe_webhook, name="stripe_webhook"),

    path("paypal/create/<str:numero>/", views.paypal_create_order, name="paypal_create_order"),
    path("paypal/capture/<str:numero>/", views.paypal_capture, name="paypal_capture_order"),

    path("succes/<str:numero>/", views.paiement_success, name="paiement_success"),
    path("erreur/", views.paiement_erreur, name="paiement_erreur"),
    path("erreur/<str:numero>/", views.paiement_erreur, name="paiement_erreur_commande"),
]
