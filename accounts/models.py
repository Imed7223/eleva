from django.conf import settings
from django.db import models
from shop.models import Produit


class ProfilClient(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='profil')
    telephone = models.CharField(max_length=30, blank=True)
    newsletter = models.BooleanField(default=True)

    def __str__(self):
        return self.user.get_username()


class Favori(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='favoris')
    produit = models.ForeignKey(Produit, on_delete=models.CASCADE, related_name='favoris')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'produit')
        ordering = ['-created_at']
