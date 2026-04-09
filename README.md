# ÉLEVA — Boutique Django de chaussures femme

Projet e-commerce Django pour une boutique de chaussures femme, avec catalogue, panier, commandes, compte client, pages éditoriales et base PostgreSQL prête pour Railway.[1]

## Fonctionnalités

- Catalogue produits avec recherche, catégories, filtres et tri.
- Panier et parcours de commande.
- Gestion du compte client.
- Pages éditoriales via l'application `core` : FAQ, livraison, retours, mentions légales, CGV, confidentialité, cookies.
- Backend Django administrable via `/admin/`.
- Déploiement compatible Railway avec PostgreSQL via `DATABASE_URL`.[1][2]

## Stack technique

| Élément | Choix |
|---|---|
| Framework | Django |
| Base de données | PostgreSQL en production, SQLite possible en local |
| Serveur applicatif | Gunicorn |
| Fichiers statiques | WhiteNoise |
| Déploiement | Railway |

## Structure du projet

```text
accounts/      Gestion du compte client
cart/          Panier
core/          Pages éditoriales et contenu transversal
orders/        Commandes
payments/      Paiement
shop/          Catalogue, produits, recherche
project/       Settings, urls, wsgi, asgi
templates/     Templates Django
static/        Assets statiques
```

## Installation locale

### 1. Cloner le projet

```bash
git clone <URL_DU_REPO>
cd eleva
```

### 2. Créer l'environnement virtuel

```bash
python -m venv .venv
```

### 3. Activer l'environnement

Sous Windows PowerShell :

```powershell
.\.venv\Scripts\Activate.ps1
```

Sous Linux/macOS :

```bash
source .venv/bin/activate
```

### 4. Installer les dépendances

```bash
pip install -r requirements.txt
```

### 5. Configurer les variables d'environnement

Créer un fichier `.env` à la racine :

```env
SECRET_KEY=change-me
DEBUG=True
ALLOWED_HOSTS=127.0.0.1,localhost
CSRF_TRUSTED_ORIGINS=http://127.0.0.1:8000,http://localhost:8000
DATABASE_URL=postgres://USER:PASSWORD@HOST:5432/DBNAME
```

Si `DATABASE_URL` n'est pas défini, le projet peut être configuré pour utiliser SQLite en local selon `settings.py`.[1]

### 6. Appliquer les migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 7. Créer un superutilisateur

```bash
python manage.py createsuperuser
```

### 8. Charger le contenu éditorial

```bash
python manage.py seed_content
```

### 9. Lancer le serveur

```bash
python manage.py runserver
```

## Qualité de code

### Flake8

Exemple de fichier `.flake8` :

```ini
[flake8]
max-line-length = 88
exclude =
    .git,
    __pycache__,
    .venv,
    venv,
    migrations,
    staticfiles,
    media,
    .pytest_cache,
    .mypy_cache
ignore =
    E203,
    W503
```

La configuration Flake8 se fait dans un fichier dédié comme `.flake8`, `setup.cfg` ou `tox.ini`.[3]

### .gitignore

Exemple minimal :

```gitignore
.env
.venv/
venv/
__pycache__/
*.pyc
db.sqlite3
media/
staticfiles/
.vscode/
.idea/
```

Les fichiers d'environnement, de cache, de base locale et de statiques générés sont généralement exclus du dépôt Git dans les projets Django.[4][5]

## Déploiement Railway

Railway permet de déployer une application Django depuis GitHub, d'ajouter PostgreSQL et de fournir `DATABASE_URL` automatiquement au service applicatif.[1][2]

### Pré-requis

- Un dépôt GitHub avec le projet.
- Un `requirements.txt` à jour.
- `gunicorn`, `whitenoise`, `dj-database-url` et `psycopg` installés.[1][6]

### Variables Railway

Ajouter au minimum :

```env
SECRET_KEY=ta-cle-secrete
DEBUG=False
ALLOWED_HOSTS=ton-app.up.railway.app
CSRF_TRUSTED_ORIGINS=https://ton-app.up.railway.app
```

`DATABASE_URL` est généralement injecté automatiquement par le service PostgreSQL Railway.[1][6]

### Procfile

```txt
web: python manage.py migrate && python manage.py collectstatic --noinput && gunicorn eleva.wsgi:application --bind 0.0.0.0:$PORT
```

Remplacer `eleva.wsgi` par le vrai nom du projet Django si nécessaire.[6]

## Pages de contenu `core`

L'application `core` sert au contenu transversal du site, ce qui évite d'en faire un doublon de l'application `shop`. Cette séparation est cohérente pour des pages comme FAQ, livraison, retours, mentions légales ou politique de confidentialité.[1]

## Commandes utiles

```bash
python manage.py check --deploy
python manage.py makemigrations
python manage.py migrate
python manage.py collectstatic --noinput
python manage.py seed_content
python manage.py runserver
```

## Admin Django

Accès :

```text
/admin/
```

Depuis l'admin, il est possible de gérer les produits, commandes, comptes et pages de contenu selon les modèles enregistrés.
