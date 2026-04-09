from django import forms
from .models import Adresse


class CheckoutForm(forms.ModelForm):
    MODE_PAIEMENT_CHOICES = (
        ('stripe', 'Stripe'),
        ('paypal', 'PayPal'),
        ('alma', 'Alma 3x'),
        ('klarna', 'Klarna 4x'),
    )

    mode_paiement = forms.ChoiceField(choices=MODE_PAIEMENT_CHOICES, widget=forms.RadioSelect)

    class Meta:
        model = Adresse
        fields = ['prenom', 'nom', 'ligne_1', 'ligne_2', 'code_postal', 'ville', 'pays', 'telephone']
