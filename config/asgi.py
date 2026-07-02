import os  # Accès aux variables d'environnement du système
from django.core.asgi import get_asgi_application  # Fonction retournant l'application ASGI de Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')  # Indique à Django quel module de settings utiliser
application = get_asgi_application()  # Point d'entrée ASGI pour les serveurs asynchrones
