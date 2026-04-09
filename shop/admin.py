from django.contrib import admin
from .models import Categorie, Marque, Couleur, Matiere, Pointure, Produit, ProduitImage, ProduitPointure, Avis


class ProduitImageInline(admin.TabularInline):
    model = ProduitImage
    extra = 1


class ProduitPointureInline(admin.TabularInline):
    model = ProduitPointure
    extra = 1


@admin.register(Produit)
class ProduitAdmin(admin.ModelAdmin):
    list_display = ('nom', 'categorie', 'marque', 'prix', 'ancien_prix', 'badge', 'actif', 'featured')
    list_filter = ('categorie', 'marque', 'badge', 'actif', 'featured', 'matiere', 'couleur')
    search_fields = ('nom', 'reference', 'description')
    prepopulated_fields = {'slug': ('nom',)}
    inlines = [ProduitImageInline, ProduitPointureInline]


@admin.register(Avis)
class AvisAdmin(admin.ModelAdmin):
    list_display = ('produit', 'user', 'note', 'publie', 'created_at')
    list_filter = ('note', 'publie')
    search_fields = ('produit__nom', 'user__username', 'titre', 'commentaire')


admin.site.register(Categorie)
admin.site.register(Marque)
admin.site.register(Couleur)
admin.site.register(Matiere)
admin.site.register(Pointure)
