import os  # Accès aux variables d'environnement du système
from django.core.wsgi import get_wsgi_application  # Fonction retournant l'application WSGI de Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')  # Indique à Django quel module de settings utiliser
application = get_wsgi_application()  # Point d'entrée WSGI pour les serveurs synchrones (gunicorn, etc.)
