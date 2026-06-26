# Django REST Framework — CRUD Users API

Projet pédagogique complet pour une formation de 2 jours sur les web services REST avec Django REST Framework.

## Fonctionnalités

- API REST CRUD complète sur les utilisateurs Django.
- Inscription publique.
- Authentification JWT avec `djangorestframework-simplejwt`.
- Permissions : admin avec CRUD complet, utilisateur standard limité à son profil.
- Recherche, tri et filtrage.
- Middleware pédagogique de log et durée de requête.
- Gestion centralisée des erreurs DRF.
- Documentation Swagger/OpenAPI.
- Debug Toolbar.
- Docker Compose.
- Configuration de déploiement Gunicorn + Nginx + systemd.
- Tests automatisés.

Django REST Framework est un toolkit pour construire des Web APIs, et Simple JWT fournit un backend JWT pour DRF. Le projet suit leur configuration officielle pour l’authentification JWT et les routes de token.

## Installation locale

```bash
cp .env.example .env
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

API : `http://127.0.0.1:8000/api/`  
Swagger : `http://127.0.0.1:8000/api/docs/`  
Admin : `http://127.0.0.1:8000/admin/`

## Lancement avec Docker

```bash
cp .env.example .env
docker compose up --build
```

Puis dans un autre terminal :

```bash
docker compose exec api python manage.py migrate
docker compose exec api python manage.py createsuperuser
```

## Endpoints principaux


| Méthode | URL                                | Description                    |
| ------- | ---------------------------------- | ------------------------------ |
| GET     | `/api/health/`                     | Health check                   |
| POST    | `/api/auth/register/`              | Inscription publique           |
| POST    | `/api/auth/token/`                 | Obtenir access + refresh token |
| POST    | `/api/auth/token/refresh/`         | Rafraîchir le token            |
| GET     | `/api/users/`                      | Lister les utilisateurs        |
| POST    | `/api/users/`                      | Créer un utilisateur           |
| GET     | `/api/users/{id}/`                 | Voir un utilisateur            |
| PATCH   | `/api/users/{id}/`                 | Modifier partiellement         |
| PUT     | `/api/users/{id}/`                 | Remplacer                      |
| DELETE  | `/api/users/{id}/`                 | Supprimer                      |
| GET     | `/api/users/me/`                   | Profil connecté                |
| POST    | `/api/users/{id}/change_password/` | Changer le mot de passe        |


## Exemples de requêtes

Voir `docs/API_EXAMPLES.md`.

## Déploiement Linux résumé

```bash
sudo apt update
sudo apt install python3-venv python3-pip nginx
cd /var/www/django-rest-users-training
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py collectstatic --noinput
sudo cp deploy/gunicorn.service /etc/systemd/system/gunicorn-drf-users.service
sudo systemctl daemon-reload
sudo systemctl enable --now gunicorn-drf-users
sudo cp deploy/nginx/django-rest-users.conf /etc/nginx/sites-available/django-rest-users
sudo ln -s /etc/nginx/sites-available/django-rest-users /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl reload nginx
```

## Tests

```bash
python manage.py test
```

## Structure

```text
config/                 Configuration Django
users/                  Application API utilisateurs
docs/                   Support pédagogique et exemples
deploy/                 Fichiers Nginx et systemd
Dockerfile              Image API
docker-compose.yml      Environnement local
```

