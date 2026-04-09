from django.db.models import Count, Q
from django.shortcuts import get_object_or_404, render
from .forms import AddToCartForm, SearchForm
from .models import Categorie, Couleur, Matiere, Pointure, Produit


def accueil(request):
    produits = Produit.objects.filter(actif=True).select_related(
        'categorie', 'marque', 'couleur', 'matiere'
    ).prefetch_related('pointures')[:12]

    context = {
        'produits': produits,
        'categories': Categorie.objects.filter(active=True),
        'pointures': Pointure.objects.all(),
        'couleurs': Couleur.objects.all(),
        'matieres': Matiere.objects.all(),
        'product_count': Produit.objects.filter(actif=True).count(),
        'search_form': SearchForm(request.GET or None),
    }
    return render(request, 'shop/accueil.html', context)


def catalogue(request):
    produits = Produit.objects.filter(actif=True).select_related(
        'categorie', 'marque', 'couleur', 'matiere'
    ).prefetch_related('pointures')

    q = request.GET.get('q')
    categories = request.GET.getlist('categorie')
    matieres = request.GET.getlist('matiere')
    couleurs = request.GET.getlist('couleur')
    tailles = request.GET.getlist('taille')
    prix_max = request.GET.get('prix_max')
    gamme_talon = request.GET.getlist('talon')
    tri = request.GET.get('tri', 'popularite')

    if q:
        produits = produits.filter(
            Q(nom__icontains=q)
            | Q(description__icontains=q)
            | Q(marque__nom__icontains=q)
            | Q(categorie__nom__icontains=q)
        )

    if categories:
        produits = produits.filter(categorie__slug__in=categories)

    if matieres:
        produits = produits.filter(matiere__nom__in=matieres)

    if couleurs:
        produits = produits.filter(couleur__nom__in=couleurs)

    if tailles:
        produits = produits.filter(pointures__pointure__valeur__in=tailles, pointures__stock__gt=0).distinct()

    if gamme_talon:
        produits = produits.filter(gamme_talon__in=gamme_talon)

    if prix_max:
        produits = produits.filter(prix__lte=prix_max)

    if tri == 'prix_croissant':
        produits = produits.order_by('prix')
    elif tri == 'prix_decroissant':
        produits = produits.order_by('-prix')
    elif tri == 'nouveautes':
        produits = produits.order_by('-created_at')
    elif tri == 'meilleures_notes':
        produits = produits.order_by('-note_moyenne', '-nb_avis')
    elif tri == 'promotions':
        produits = produits.exclude(ancien_prix__isnull=True).order_by('prix')
    else:
        produits = produits.order_by('-featured', '-nb_avis', '-created_at')

    context = {
        'produits': produits,
        'product_count': produits.count(),
        'categories': Categorie.objects.filter(active=True).annotate(total=Count('produits')),
        'pointures': Pointure.objects.all(),
        'couleurs': Couleur.objects.all(),
        'matieres': Matiere.objects.all(),
        'search_form': SearchForm(request.GET or None),
    }
    return render(request, 'shop/catalogue.html', context)


def produit_detail(request, slug):
    produit = get_object_or_404(
        Produit.objects.select_related('categorie', 'marque', 'couleur', 'matiere').prefetch_related(
            'pointures__pointure', 'images', 'avis'
        ),
        slug=slug,
        actif=True
    )
    form = AddToCartForm(produit=produit)
    return render(request, 'shop/produit_detail.html', {'produit': produit, 'form': form})


def guide_tailles(request):
    return render(request, 'shop/guide_tailles.html', {
        'title': 'Guide des tailles'
    })
