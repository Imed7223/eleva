from django.conf import settings
from django.db import models
from shop.models import Produit, ProduitPointure


class Adresse(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='adresses')
    prenom = models.CharField(max_length=120)
    nom = models.CharField(max_length=120)
    ligne_1 = models.CharField(max_length=255)
    ligne_2 = models.CharField(max_length=255, blank=True)
    code_postal = models.CharField(max_length=20)
    ville = models.CharField(max_length=120)
    pays = models.CharField(max_length=120, default='France')
    telephone = models.CharField(max_length=30, blank=True)
    principale = models.BooleanField(default=False)

    def __str__(self):
        return f'{self.prenom} {self.nom} - {self.ville}'


class Commande(models.Model):
    STATUS_CHOICES = (
        ('pending', 'En attente'),
        ('paid', 'Payée'),
        ('processing', 'En préparation'),
        ('shipped', 'Expédiée'),
        ('delivered', 'Livrée'),
        ('cancelled', 'Annulée'),
    )

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='commandes'
    )

    numero = models.CharField(max_length=30, unique=True)

    statut = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='pending'
    )

    adresse_livraison = models.ForeignKey(
        Adresse,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='+'
    )
    sous_total = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    frais_livraison = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    total = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    mode_paiement = models.CharField(max_length=50, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.numero


class LigneCommande(models.Model):
    commande = models.ForeignKey(Commande, on_delete=models.CASCADE, related_name='lignes')
    produit = models.ForeignKey(Produit, on_delete=models.PROTECT)
    produit_pointure = models.ForeignKey(ProduitPointure, on_delete=models.PROTECT)
    nom_produit = models.CharField(max_length=180)
    pointure = models.PositiveIntegerField()
    quantite = models.PositiveIntegerField(default=1)
    prix_unitaire = models.DecimalField(max_digits=10, decimal_places=2)

    @property
    def total_ligne(self):
        return self.quantite * self.prix_unitaire
