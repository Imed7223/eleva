from django.contrib import admin
from .models import Adresse, Commande, LigneCommande


class LigneCommandeInline(admin.TabularInline):
    model = LigneCommande
    extra = 0


@admin.register(Commande)
class CommandeAdmin(admin.ModelAdmin):
    list_display = ('numero', 'user', 'statut', 'total', 'mode_paiement', 'created_at')
    list_filter = ('statut', 'mode_paiement', 'created_at')
    search_fields = ('numero', 'user__username')
    inlines = [LigneCommandeInline]


admin.site.register(Adresse)
