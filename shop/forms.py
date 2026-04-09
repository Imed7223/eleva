from django import forms
from .models import Avis, ProduitPointure


class SearchForm(forms.Form):
    q = forms.CharField(
        required=False,
        label='',
        widget=forms.TextInput(attrs={'placeholder': 'Rechercher des chaussures, marques, styles...'})
    )


class AddToCartForm(forms.Form):
    pointure_id = forms.ModelChoiceField(
        queryset=ProduitPointure.objects.none(),
        empty_label=None,
        widget=forms.RadioSelect
    )
    quantite = forms.IntegerField(min_value=1, initial=1)

    def __init__(self, *args, produit=None, **kwargs):
        super().__init__(*args, **kwargs)
        if produit:
            self.fields['pointure_id'].queryset = produit.pointures.filter(stock__gt=0).select_related('pointure')


class AvisForm(forms.ModelForm):
    class Meta:
        model = Avis
        fields = ['note', 'titre', 'commentaire']
