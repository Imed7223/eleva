from django.contrib.auth.decorators import login_required
from django.contrib.auth import login
from django.shortcuts import render, redirect
from .forms import CustomUserCreationForm
from django.contrib.auth.forms import UserChangeForm
from orders.models import Commande


@login_required
def mon_compte(request):
    commandes = Commande.objects.filter(user=request.user)

    total_commandes = commandes.count()
    en_attente = commandes.filter(statut='en_attente').count()
    dernieres_commandes = commandes.order_by('-date')[:5]

    return render(request, 'accounts/mon_compte.html', {
        'total_commandes': total_commandes,
        'en_attente': en_attente,
        'dernieres_commandes': dernieres_commandes,
    })


@login_required
def edit_profile(request):
    if request.method == 'POST':
        form = UserChangeForm(request.POST, instance=request.user)
        if form.is_valid():
            form.save()
            return redirect('accounts:mon_compte')
    else:
        form = UserChangeForm(instance=request.user)

    return render(request, 'accounts/edit_profile.html', {'form': form})


def signup(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('accounts:mon_compte')
    else:
        form = CustomUserCreationForm()

    return render(request, 'accounts/signup.html', {'form': form})


def save(self, commit=True):
    user = super().save(commit=False)
    user.email = self.cleaned_data['email']
    if commit:
        user.save()
    return user
