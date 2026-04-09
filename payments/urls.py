from django.urls import path
from . import views

app_name = 'payments'

urlpatterns = [
    path('test/', views.paiement_test, name='test'),
    path('stripe/create-checkout-session/', views.create_checkout_session, name='create_checkout_session'),
    path('stripe/success/', views.stripe_success, name='success'),
    path('stripe/cancel/', views.stripe_cancel, name='cancel'),
    path('stripe/webhook/', views.stripe_webhook, name='webhook'),
]
