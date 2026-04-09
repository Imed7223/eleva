from django.core.management.base import BaseCommand
from django.utils.text import slugify
from core.models import PageContent


class Command(BaseCommand):
    help = 'Remplit les pages légales et éditoriales obligatoires'

    def handle(self, *args, **options):
        self.stdout.write('🚀 Création des pages de contenu ÉLEVA...')

        # Supprime l'ancien contenu si existant
        PageContent.objects.all().delete()

        pages = [
            {
                'type_page': 'faq',
                'titre': 'FAQ - Questions fréquentes',
                'resume': (
                    'Retrouvez les réponses à toutes vos questions sur les commandes, '
                    'livraisons, retours et paiements.'
                ),
                'contenu': '''
## Commandes
**Comment passer commande ?**
Ajoutez vos chaussures favorites au panier, puis cliquez sur "Commander". Créez un compte ou connectez-vous,
vérifiez votre adresse de livraison et choisissez votre mode de paiement.

**Puis-je modifier ma commande après validation ?**
Une fois la commande validée et payée, elle est transmise immédiatement à notre entrepôt.
Les modifications ne sont plus possibles.

## Livraisons
**Quels sont les délais de livraison ?**
Colissimo : 3-5 jours ouvrés | Mondial Relay : 4-6 jours | DHL Express : 24-48h.

**La livraison est-elle offerte ?**
Oui, dès 80€ d\'achat ! Sinon : Colissimo 4,90€, Mondial Relay 2,90€, DHL 9,90€.

## Retours
**Puis-je retourner un article ?**
Oui, sous 30 jours à compter de la réception. Les retours sont gratuits.

**Comment faire un retour ?**
Connectez-vous à votre compte > "Mes commandes" > "Retourner cet article".
Imprimez l\'étiquette prépayée et collez-la sur votre colis.

## Paiements
**Quels moyens de paiement acceptez-vous ?**
Carte bancaire (Visa, Mastercard), PayPal, Apple Pay, Alma (3x sans frais dès 100€), Klarna (4x).

**Le paiement est-il sécurisé ?**
100% ! Stripe et PayPal certifiés PCI-DSS. Vos données sont chiffrées 256 bits.
                ''',
                'ordre': 1
            },
            {
                'type_page': 'shipping',
                'titre': 'Livraison & Frais de port',
                'resume': 'Colissimo, Mondial Relay, DHL Express. Gratuit dès 80€. Suivi en temps réel.',
                'contenu': '''
# Options de livraison

## 📦 Colissimo (Domicile)
- **Délai** : 3-5 jours ouvrés
- **Prix** : 4,90€ (gratuit dès 80€)
- **Livraison** : À votre domicile entre 8h-18h
- **Signature** : Recommandée

## 📍 Mondial Relay (Point relais)
- **Délai** : 4-6 jours ouvrés
- **Prix** : 2,90€ (gratuit dès 80€)
- **Livraison** : Bureau de poste, tabac presse, laundrette
- **Horaires** : Variables selon le point relais

## ✈️ DHL Express (24-48h)
- **Délai** : 24-48h ouvrées
- **Prix** : 9,90€
- **Livraison** : Domicile avec créneau horaire précis
- **Signature** : Obligatoire

## Zones géographiques
**France métropolitaine** : Toutes les options disponibles
**Corse** : Colissimo uniquement (+2€)
**DOM-TOM** : Sur devis
**Europe** : Sur demande au +33 4 76 00 00 00
                ''',
                'ordre': 2
            },
            {
                'type_page': 'returns',
                'titre': 'Retours & Remboursements',
                'resume': '30 jours pour changer d\'avis. Retours gratuits. Remboursement sous 48h.',
                'contenu': '''
# Politique de retour

## ⏰ Délai de rétractation
**30 jours calendaires** à compter de la réception de votre colis.

## 💸 Frais de retour
**100% gratuits** - Étiquette prépayée générée depuis votre compte client.

## ✅ Conditions
- Produit **non porté**, **non abîmé**, dans son emballage d\'origine
- Toutes les étiquettes (boîte + produit) présentes
- Produit **propre** (semelles non souillées)

## 💳 Remboursement
- **Sous 48h** après réception en entrepôt
- **Montant total** (produit + frais de port aller)
- Sur le même moyen de paiement utilisé

## 🚫 Exceptions
- **Produits soldés** : remboursement en avoir
- **Personnalisation** : non retourné
- **Articles d\'hygiène** (emballage ouvert) : non retourné
                ''',
                'ordre': 3
            },
            {
                'type_page': 'legal',
                'titre': 'Mentions légales',
                'resume': 'ÉLEVA - SIRET 123 456 789 00012 - Auto-entrepreneur',
                'contenu': '''
# Mentions légales

**ÉLEVA**
Auto-entrepreneur - SIRET : 123 456 789 00012
Siège social : 12 Rue des Chaussures, 38000 Grenoble
Tél : +33 4 76 00 00 00 | Email : contact@eleva.fr
TVA intracommunautaire : FR12 345 678 900

**Hébergement** : Railway.app
**Paiement sécurisé** : Stripe PCI-DSS Level 1

**Directeur de publication** : Marie Dupont
**Crédits photos** : ÉLEVA Studio

Conformément aux dispositions de la loi n° 2004-575 du 21 juin 2004 pour la confiance dans l\'économie numérique,
le site www.eleva.fr a fait l\'objet d\'une déclaration auprès de la CNIL.
                ''',
                'ordre': 4
            },
            {
                'type_page': 'cgv',
                'titre': 'Conditions Générales de Vente',
                'resume': 'Conditions d\'achat, droit de rétractation, livraisons, paiements.',
                'contenu': '''
# Conditions Générales de Vente

## 1. Objet
Les présentes CGV régissent les relations contractuelles entre ÉLEVA et le Client.

## 2. Commande
La commande ne peut être considérée comme définitive qu’après :
- Acceptation des présentes CGV
- Paiement complet
- Confirmation par email

## 3. Prix
Tous les prix sont exprimés en euros (€) HT et TTC.

## 4. Paiement
Paiement sécurisé par carte bancaire, PayPal ou Alma (3x sans frais).

## 5. Livraison
Les produits sont livrés à l\'adresse indiquée par le Client dans un délai maximum de 10 jours.

## 6. Droit de rétractation
Conformément aux dispositions légales, le Client dispose d\'un délai de rétractation de 14 jours.

## 7. Garantie
Tous nos produits bénéficient de la garantie légale de conformité.
                ''',
                'ordre': 5
            },
            {
                'type_page': 'privacy',
                'titre': 'Politique de confidentialité',
                'resume': 'Protection de vos données personnelles selon RGPD.',
                'contenu': '''
# Politique de confidentialité

## Données collectées
- Nom, prénom, email, adresse
- Historique des commandes
- Données de navigation (cookies)

## Utilisation
- Gestion des commandes
- Communication commerciale (désabonnement possible)
- Amélioration du site

## Conservation
Données clients : durée de la relation commerciale + 5 ans fiscaux.

## Vos droits RGPD
**Accès** | **Rectification** | **Opposition** | **Portabilité** | **Suppression**

Contactez : dpo@eleva.fr
                ''',
                'ordre': 6
            },
            {
                'type_page': 'cookies',
                'titre': 'Gestion des cookies',
                'resume': 'Nous utilisons les cookies pour améliorer votre expérience.',
                'contenu': '''
# Cookies

## Fonctionnement du site
**Cookies essentiels** - Sauvegarde du panier, préférences, authentification.

## Statistiques
**Google Analytics** - Anonymisé - Audience et performance du site.

## Publicité
**Facebook Pixel** - Retargeting sur réseaux sociaux.

## Refus des cookies
Vous pouvez désactiver les cookies dans les paramètres de votre navigateur,
mais certaines fonctionnalités seront limitées.
                ''',
                'ordre': 7
            }
        ]

        for page_data in pages:
            PageContent.objects.get_or_create(
                slug=slugify(page_data['titre']),
                defaults=page_data
            )
            self.stdout.write(
                self.style.SUCCESS(f'✅ Créée : {page_data["titre"]}')
            )

        self.stdout.write(self.style.SUCCESS('🎉 Toutes les pages ont été créées !'))
