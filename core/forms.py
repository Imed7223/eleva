from django import forms
from .models import ContactMessage


class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ['nom', 'email', 'telephone', 'sujet', 'message']
        widgets = {
            'nom': forms.TextInput(attrs={'placeholder': 'Votre nom'}),
            'email': forms.EmailInput(attrs={'placeholder': 'Votre email'}),
            'telephone': forms.TextInput(attrs={'placeholder': 'Votre téléphone'}),
            'sujet': forms.TextInput(attrs={'placeholder': 'Sujet de votre demande'}),
            'message': forms.Textarea(attrs={'rows': 6, 'placeholder': 'Écrivez votre message...'}),
        }
