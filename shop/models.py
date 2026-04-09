from django.conf import settings
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models
from django.utils.text import slugify


class TimeStampedModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True


class Categorie(TimeStampedModel):
    nom = models.CharField(max_length=120, unique=True)
    slug = models.SlugField(unique=True, blank=True)
    ordre = models.PositiveIntegerField(default=0)
    active = models.BooleanField(default=True)

    class Meta:
        ordering = ['ordre', 'nom']

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.nom)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.nom


class Marque(TimeStampedModel):
    nom = models.CharField(max_length=120, unique=True)
    slug = models.SlugField(unique=True, blank=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.nom)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.nom


class Couleur(TimeStampedModel):
    nom = models.CharField(max_length=80, unique=True)
    code_hex = models.CharField(max_length=7, default='#000000')

    def __str__(self):
        return self.nom


class Matiere(TimeStampedModel):
    nom = models.CharField(max_length=120, unique=True)

    def __str__(self):
        return self.nom


class Pointure(TimeStampedModel):
    valeur = models.PositiveIntegerField(unique=True)

    class Meta:
        ordering = ['valeur']

    def __str__(self):
        return str(self.valeur)


class Produit(TimeStampedModel):
    BADGES = (('new', 'Nouveau'), ('promo', 'Promotion'), ('bestseller', 'Best-seller'))
    TALONS = (('plat', 'Plat'), ('bas', 'Bas'), ('moyen', 'Moyen'), ('haut', 'Haut'))

    categorie = models.ForeignKey(Categorie, on_delete=models.PROTECT, related_name='produits')
    marque = models.ForeignKey(Marque, on_delete=models.PROTECT, related_name='produits')
    couleur = models.ForeignKey(Couleur, on_delete=models.PROTECT, related_name='produits')
    matiere = models.ForeignKey(Matiere, on_delete=models.PROTECT, related_name='produits')

    nom = models.CharField(max_length=180)
    slug = models.SlugField(unique=True, blank=True)
    reference = models.CharField(max_length=60, unique=True)
    description = models.TextField(blank=True)

    prix = models.DecimalField(max_digits=10, decimal_places=2)
    ancien_prix = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)

    badge = models.CharField(max_length=20, choices=BADGES, blank=True)
    hauteur_talon_cm = models.DecimalField(max_digits=4, decimal_places=1, null=True, blank=True)
    gamme_talon = models.CharField(max_length=20, choices=TALONS, blank=True)
    type_talon = models.CharField(max_length=60, blank=True)

    note_moyenne = models.DecimalField(max_digits=3, decimal_places=2, default=0)
    nb_avis = models.PositiveIntegerField(default=0)

    fabrication = models.CharField(max_length=120, blank=True, default='Portugal')
    semelle = models.CharField(max_length=120, blank=True, default='Cuir avec antidérapant')

    actif = models.BooleanField(default=True)
    featured = models.BooleanField(default=False)
    emoji_placeholder = models.CharField(max_length=10, blank=True, default='👠')

    class Meta:
        ordering = ['-featured', '-created_at']

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(f'{self.nom}-{self.reference}')
        super().save(*args, **kwargs)

    @property
    def en_promo(self):
        return bool(self.ancien_prix and self.ancien_prix > self.prix)

    @property
    def reduction_pourcent(self):
        if self.en_promo:
            return round((1 - (self.prix / self.ancien_prix)) * 100)
        return 0

    def __str__(self):
        return self.nom


class ProduitImage(TimeStampedModel):
    produit = models.ForeignKey(Produit, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(upload_to='produits/', blank=True, null=True)
    alt = models.CharField(max_length=180, blank=True)
    principale = models.BooleanField(default=False)
    ordre = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['ordre', 'id']


class ProduitPointure(TimeStampedModel):
    produit = models.ForeignKey(Produit, on_delete=models.CASCADE, related_name='pointures')
    pointure = models.ForeignKey(Pointure, on_delete=models.PROTECT, related_name='produits')
    stock = models.PositiveIntegerField(default=0)
    sku = models.CharField(max_length=80, unique=True)

    class Meta:
        unique_together = ('produit', 'pointure')
        ordering = ['pointure__valeur']

    @property
    def disponible(self):
        return self.stock > 0

    def __str__(self):
        return f'{self.produit.nom} - {self.pointure.valeur}'


class Avis(TimeStampedModel):
    produit = models.ForeignKey(Produit, on_delete=models.CASCADE, related_name='avis')
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='avis_produits')
    note = models.PositiveSmallIntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)])
    titre = models.CharField(max_length=120, blank=True)
    commentaire = models.TextField(blank=True)
    publie = models.BooleanField(default=True)

    class Meta:
        unique_together = ('produit', 'user')
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.produit.nom} - {self.note}/5'
