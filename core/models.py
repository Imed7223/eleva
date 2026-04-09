from django.db import models
from django.utils.text import slugify


class PageContent(models.Model):
    PAGE_TYPES = (
        ('about', 'À propos'),
        ('contact', 'Contact'),
        ('faq', 'FAQ'),
        ('shipping', 'Livraison'),
        ('returns', 'Retours'),
        ('legal', 'Mentions légales'),
        ('privacy', 'Politique de confidentialité'),
        ('cgv', 'CGV'),
        ('cookies', 'Cookies'),
        ('custom', 'Page personnalisée'),
    )

    titre = models.CharField(max_length=180)
    slug = models.SlugField(unique=True, blank=True)
    type_page = models.CharField(max_length=20, choices=PAGE_TYPES, default='custom')
    resume = models.CharField(max_length=255, blank=True)
    contenu = models.TextField()
    actif = models.BooleanField(default=True)
    menu_footer = models.BooleanField(default=True)
    ordre = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['ordre', 'titre']
        verbose_name = "Page de contenu"
        verbose_name_plural = "Pages de contenu"

    def save(self, *args, **kwargs):
        if not self.slug:
            base = self.titre if self.type_page == 'custom' else self.get_type_page_display()
            self.slug = slugify(base)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.titre


class ContactMessage(models.Model):
    STATUTS = (
        ('new', 'Nouveau'),
        ('read', 'Lu'),
        ('replied', 'Répondu'),
        ('closed', 'Clos'),
    )

    nom = models.CharField(max_length=120)
    email = models.EmailField()
    telephone = models.CharField(max_length=30, blank=True)
    sujet = models.CharField(max_length=180)
    message = models.TextField()
    statut = models.CharField(max_length=20, choices=STATUTS, default='new')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = "Message de contact"
        verbose_name_plural = "Messages de contact"

    def __str__(self):
        return f"{self.nom} - {self.sujet}"
