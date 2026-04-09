from django.core.management.base import BaseCommand
from shop.models import Categorie, Marque, Couleur, Matiere, Pointure, Produit, ProduitPointure

PRODUCTS = [
    {'nom': 'Escarpin Éléonore', 'reference': 'EL-2025-001', 'prix': 89, 'ancien_prix': None,
     'badge': 'bestseller', 'categorie': 'Escarpins', 'couleur': 'Noir', 'hex': '#000000',
     'matiere': 'Cuir véritable', 'emoji': '👠', 'talon': 7, 'gamme_talon': 'moyen'},
    {'nom': 'Sandale Riviera', 'reference': 'EL-2025-002', 'prix': 65, 'ancien_prix': 95,
     'badge': 'promo', 'categorie': 'Sandales', 'couleur': 'Camel', 'hex': '#b8926a',
     'matiere': 'Cuir véritable', 'emoji': '👡', 'talon': 5, 'gamme_talon': 'bas'},
    {'nom': 'Ballerine Parisienne', 'reference': 'EL-2025-003', 'prix': 59, 'ancien_prix': None,
     'badge': 'new', 'categorie': 'Ballerines', 'couleur': 'Beige', 'hex': '#e8e4de',
     'matiere': 'Cuir synthétique', 'emoji': '🥿', 'talon': 0, 'gamme_talon': 'plat'},
    {'nom': 'Bottine Céleste', 'reference': 'EL-2025-004', 'prix': 129, 'ancien_prix': 160,
     'badge': 'promo', 'categorie': 'Bottines', 'couleur': 'Noir', 'hex': '#000000',
     'matiere': 'Cuir véritable', 'emoji': '👢', 'talon': 4, 'gamme_talon': 'bas'},
    {'nom': 'Escarpin Rubis', 'reference': 'EL-2025-005', 'prix': 99, 'ancien_prix': None,
     'badge': '', 'categorie': 'Escarpins', 'couleur': 'Rouge', 'hex': '#c0392b', 'matiere': 'Verni',
     'emoji': '👠', 'talon': 9, 'gamme_talon': 'haut'},
    {'nom': 'Mule Côte d’Azur', 'reference': 'EL-2025-006', 'prix': 49, 'ancien_prix': 69,
     'badge': 'promo', 'categorie': 'Mules', 'couleur': 'Or', 'hex': '#c8a96e', 'matiere': 'Synthétique',
     'emoji': '👡', 'talon': 4, 'gamme_talon': 'bas'},
    {'nom': 'Sneaker Lumière', 'reference': 'EL-2025-007', 'prix': 79, 'ancien_prix': None, 'badge': 'new',
     'categorie': 'Sneakers', 'couleur': 'Blanc', 'hex': '#ffffff', 'matiere': 'Tissu', 'emoji': '👟',
     'talon': 0, 'gamme_talon': 'plat'},
    {'nom': 'Sandale Athéna', 'reference': 'EL-2025-008', 'prix': 85, 'ancien_prix': None, 'badge': '',
     'categorie': 'Sandales', 'couleur': 'Marine', 'hex': '#1a3a5c', 'matiere': 'Cuir véritable',
     'emoji': '👡', 'talon': 6, 'gamme_talon': 'moyen'},
]


class Command(BaseCommand):
    help = "Insère les données de démonstration ÉLEVA"

    def handle(self, *args, **kwargs):
        marque, _ = Marque.objects.get_or_create(nom='ÉLEVA')

        for size in [35, 36, 37, 38, 39, 40, 41]:
            Pointure.objects.get_or_create(valeur=size)

        for item in PRODUCTS:
            categorie, _ = Categorie.objects.get_or_create(nom=item['categorie'])
            couleur, _ = Couleur.objects.get_or_create(nom=item['couleur'], defaults={'code_hex': item['hex']})
            matiere, _ = Matiere.objects.get_or_create(nom=item['matiere'])

            produit, created = Produit.objects.get_or_create(
                reference=item['reference'],
                defaults={
                    'nom': item['nom'],
                    'categorie': categorie,
                    'marque': marque,
                    'couleur': couleur,
                    'matiere': matiere,
                    'prix': item['prix'],
                    'ancien_prix': item['ancien_prix'],
                    'badge': item['badge'],
                    'description': f"{item['nom']} pensée pour conjuguer élégance, confort et silhouette féminine.",
                    'hauteur_talon_cm': item['talon'],
                    'gamme_talon': item['gamme_talon'],
                    'type_talon': 'aiguille' if item['talon'] >= 7 else 'carré',
                    'emoji_placeholder': item['emoji'],
                    'featured': True,
                }
            )

            for size in Pointure.objects.all():
                ProduitPointure.objects.get_or_create(
                    produit=produit,
                    pointure=size,
                    defaults={
                        'stock': 0 if size.valeur == 41 and produit.reference in ['EL-2025-004'] else 5,
                        'sku': f"{produit.reference}-{size.valeur}",
                    }
                )

        self.stdout.write(self.style.SUCCESS("Seed ÉLEVA terminé."))
