from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render
from .forms import ContactForm
from .models import PageContent


def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Votre message a bien été envoyé. Nous vous répondrons rapidement.")
            return redirect('core:contact')
    else:
        form = ContactForm()

    return render(request, 'core/contact.html', {'form': form})


def page_detail(request, slug):
    page = get_object_or_404(PageContent, slug=slug, actif=True)
    return render(request, 'core/page_detail.html', {'page': page})


def faq(request):
    page = PageContent.objects.filter(type_page='faq', actif=True).first()
    return render(request, 'core/page_detail.html', {'page': page})


def shipping(request):
    page = PageContent.objects.filter(type_page='shipping', actif=True).first()
    return render(request, 'core/page_detail.html', {'page': page})


def returns(request):
    page = PageContent.objects.filter(type_page='returns', actif=True).first()
    return render(request, 'core/page_detail.html', {'page': page})


def legal(request):
    page = PageContent.objects.filter(type_page='legal', actif=True).first()
    return render(request, 'core/page_detail.html', {'page': page})


def privacy(request):
    page = PageContent.objects.filter(type_page='privacy', actif=True).first()
    return render(request, 'core/page_detail.html', {'page': page})


def cgv(request):
    page = PageContent.objects.filter(type_page='cgv', actif=True).first()
    return render(request, 'core/page_detail.html', {'page': page})


def cookies(request):
    page = PageContent.objects.filter(type_page='cookies', actif=True).first()
    return render(request, 'core/page_detail.html', {'page': page})
