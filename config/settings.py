from pathlib import Path  # Outil orienté objet pour manipuler les chemins de fichiers
from datetime import timedelta  # Représente une durée (utilisée pour la validité des tokens JWT)
from decouple import config, Csv  # Lit les variables d'environnement (config) et parse les listes CSV (Csv)

BASE_DIR = Path(__file__).resolve().parent.parent  # Racine du projet : dossier parent du dossier config

SECRET_KEY = config('SECRET_KEY', default='dev-only-secret-key')  # Clé secrète Django, lue depuis l'env avec une valeur de repli pour le dev
DEBUG = config('DEBUG', default=True, cast=bool)  # Mode debug activé/désactivé, converti en booléen
ALLOWED_HOSTS = config('ALLOWED_HOSTS', default='localhost,127.0.0.1', cast=Csv())  # Domaines autorisés à servir l'app, en liste

INSTALLED_APPS = [  # Liste des applications Django activées dans le projet
    'django.contrib.admin',  # Interface d'administration intégrée
    'django.contrib.auth',  # Système d'authentification et modèle User
    'django.contrib.contenttypes',  # Framework de types de contenu (dépendance interne)
    'django.contrib.sessions',  # Gestion des sessions utilisateur
    'django.contrib.messages',  # Système de messages flash
    'django.contrib.staticfiles',  # Gestion des fichiers statiques
    'rest_framework',  # Django REST Framework (API)
    'rest_framework_simplejwt.token_blacklist',  # Blacklist des tokens JWT (déconnexion/rotation)
    'django_filters',  # Filtrage des querysets via l'URL
    'corsheaders',  # Gestion des en-têtes CORS (requêtes cross-origin)
    'drf_spectacular',  # Génération automatique du schéma OpenAPI/Swagger
    'debug_toolbar',  # Barre d'outils de debug en développement
    'users',  # Notre application locale de gestion des utilisateurs
]

MIDDLEWARE = [  # Chaîne de middlewares exécutés à chaque requête/réponse (ordre important)
    'django.middleware.security.SecurityMiddleware',  # En-têtes de sécurité HTTP
    'whitenoise.middleware.WhiteNoiseMiddleware',  # Sert les fichiers statiques en production
    'corsheaders.middleware.CorsMiddleware',  # Ajoute les en-têtes CORS (doit être placé haut)
    'django.contrib.sessions.middleware.SessionMiddleware',  # Active les sessions
    'django.middleware.common.CommonMiddleware',  # Traitements communs (URL, en-têtes)
    'django.middleware.csrf.CsrfViewMiddleware',  # Protection contre les attaques CSRF
    'django.contrib.auth.middleware.AuthenticationMiddleware',  # Associe l'utilisateur à la requête
    'django.contrib.messages.middleware.MessageMiddleware',  # Gère les messages flash
    'django.middleware.clickjacking.XFrameOptionsMiddleware',  # Protection contre le clickjacking
    'debug_toolbar.middleware.DebugToolbarMiddleware',  # Active la barre de debug
    'users.middleware.RequestLogMiddleware',  # Notre middleware maison qui loggue la durée des requêtes
]

ROOT_URLCONF = 'config.urls'  # Module Python contenant la configuration des URLs racine

TEMPLATES = [  # Configuration du moteur de templates
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',  # Moteur de templates utilisé
        'DIRS': [BASE_DIR / 'templates'],  # Dossiers supplémentaires où chercher les templates
        'APP_DIRS': True,  # Cherche aussi les templates dans chaque application
        'OPTIONS': {
            'context_processors': [  # Fonctions injectant des variables dans tous les templates
                'django.template.context_processors.debug',  # Ajoute la variable debug
                'django.template.context_processors.request',  # Ajoute la requête courante
                'django.contrib.auth.context_processors.auth',  # Ajoute l'utilisateur et ses permissions
                'django.contrib.messages.context_processors.messages',  # Ajoute les messages flash
            ],
        },
    },
]

WSGI_APPLICATION = 'config.wsgi.application'  # Point d'entrée WSGI pour les serveurs de production

DB_ENGINE = config('DB_ENGINE', default='django.db.backends.sqlite3')  # Moteur de base de données choisi (SQLite par défaut)
if DB_ENGINE == 'django.db.backends.sqlite3':  # Cas où l'on utilise SQLite (développement)
    DATABASES = {'default': {'ENGINE': DB_ENGINE, 'NAME': BASE_DIR / config('DB_NAME', default='db.sqlite3')}}  # Config SQLite : fichier local
else:  # Cas d'une base distante (PostgreSQL par exemple)
    DATABASES = {
        'default': {
            'ENGINE': DB_ENGINE,  # Moteur de base de données
            'NAME': config('DB_NAME'),  # Nom de la base
            'USER': config('DB_USER'),  # Utilisateur de connexion
            'PASSWORD': config('DB_PASSWORD'),  # Mot de passe de connexion
            'HOST': config('DB_HOST', default='localhost'),  # Hôte de la base
            'PORT': config('DB_PORT', default='5432'),  # Port de la base
        }
    }

AUTH_PASSWORD_VALIDATORS = [  # Règles de validation de la robustesse des mots de passe
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},  # Interdit un mdp trop proche des infos utilisateur
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},  # Impose une longueur minimale
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},  # Refuse les mots de passe trop courants
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},  # Refuse les mots de passe uniquement numériques
]

LANGUAGE_CODE = 'fr-fr'  # Langue par défaut de l'interface
TIME_ZONE = 'Europe/Paris'  # Fuseau horaire du projet
USE_I18N = True  # Active le système de traduction/internationalisation
USE_TZ = True  # Stocke les dates en UTC et gère les fuseaux horaires

STATIC_URL = 'static/'  # Préfixe d'URL pour les fichiers statiques
STATIC_ROOT = BASE_DIR / 'staticfiles'  # Dossier où sont collectés les statiques pour la production
STATICFILES_STORAGE = 'whitenoise.storage.CompressedManifestStaticFilesStorage'  # Compression et versionnage des statiques via WhiteNoise
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'  # Type de clé primaire auto-générée par défaut

INTERNAL_IPS = ['127.0.0.1']  # IPs pour lesquelles la debug toolbar s'affiche
CORS_ALLOWED_ORIGINS = config('CORS_ALLOWED_ORIGINS', default='', cast=Csv())  # Origines autorisées pour les requêtes cross-origin

REST_FRAMEWORK = {  # Configuration globale de Django REST Framework
    'DEFAULT_AUTHENTICATION_CLASSES': (  # Méthodes d'authentification acceptées
        'rest_framework_simplejwt.authentication.JWTAuthentication',  # Authentification par token JWT
        'rest_framework.authentication.SessionAuthentication',  # Authentification par session (utile pour l'API navigable)
    ),
    'DEFAULT_PERMISSION_CLASSES': ('rest_framework.permissions.IsAuthenticated',),  # Par défaut : accès réservé aux authentifiés
    'DEFAULT_FILTER_BACKENDS': (  # Backends de filtrage disponibles par défaut
        'django_filters.rest_framework.DjangoFilterBackend',  # Filtrage par champs exacts
        'rest_framework.filters.SearchFilter',  # Recherche textuelle
        'rest_framework.filters.OrderingFilter',  # Tri des résultats
    ),
    'DEFAULT_SCHEMA_CLASS': 'drf_spectacular.openapi.AutoSchema',  # Classe générant le schéma OpenAPI
    'EXCEPTION_HANDLER': 'users.exceptions.custom_exception_handler',  # Gestionnaire d'erreurs personnalisé
}

SIMPLE_JWT = {  # Configuration de la librairie SimpleJWT
    'ACCESS_TOKEN_LIFETIME': timedelta(minutes=30),  # Durée de validité du token d'accès
    'REFRESH_TOKEN_LIFETIME': timedelta(days=1),  # Durée de validité du token de rafraîchissement
    'ROTATE_REFRESH_TOKENS': True,  # Génère un nouveau refresh token à chaque rafraîchissement
    'BLACKLIST_AFTER_ROTATION': True,  # Invalide l'ancien refresh token après rotation
    'AUTH_HEADER_TYPES': ('Bearer',),  # Préfixe attendu dans l'en-tête Authorization
}

SPECTACULAR_SETTINGS = {  # Configuration de la documentation OpenAPI (drf-spectacular)
    'TITLE': 'Formation API REST - Gestion des utilisateurs',  # Titre affiché dans la doc
    'DESCRIPTION': 'API pédagogique Django REST Framework avec CRUD utilisateurs, JWT, permissions et déploiement.',  # Description de l'API
    'VERSION': '1.0.0',  # Version de l'API
}
