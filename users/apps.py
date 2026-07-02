from django.apps import AppConfig  # Classe de base pour configurer une application Django


class UsersConfig(AppConfig):  # Configuration de l'application "users"
    default_auto_field = 'django.db.models.BigAutoField'  # Type de clé primaire auto-générée par défaut
    name = 'users'  # Nom de l'application (doit correspondre au dossier)
