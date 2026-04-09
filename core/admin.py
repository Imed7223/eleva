from django.contrib import admin
from .models import ContactMessage, PageContent


@admin.register(PageContent)
class PageContentAdmin(admin.ModelAdmin):
    list_display = ('titre', 'type_page', 'actif', 'menu_footer', 'ordre', 'updated_at')
    list_filter = ('type_page', 'actif', 'menu_footer')
    search_fields = ('titre', 'resume', 'contenu')
    prepopulated_fields = {'slug': ('titre',)}


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('nom', 'email', 'sujet', 'statut', 'created_at')
    list_filter = ('statut', 'created_at')
    search_fields = ('nom', 'email', 'sujet', 'message')
