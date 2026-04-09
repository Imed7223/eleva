from django.urls import path
from . import views

app_name = 'core'

urlpatterns = [
    path('contact/', views.contact, name='contact'),
    path('faq/', views.faq, name='faq'),
    path('livraison/', views.shipping, name='shipping'),
    path('retours/', views.returns, name='returns'),
    path('mentions-legales/', views.legal, name='legal'),
    path('politique-confidentialite/', views.privacy, name='privacy'),
    path('cgv/', views.cgv, name='cgv'),
    path('cookies/', views.cookies, name='cookies'),
    path('pages/<slug:slug>/', views.page_detail, name='page_detail'),
]
