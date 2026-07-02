from rest_framework.permissions import SAFE_METHODS, BasePermission  # SAFE_METHODS : méthodes en lecture (GET, HEAD, OPTIONS) ; BasePermission : classe de base


class IsAdminOrSelfReadOnly(BasePermission):  # Permission personnalisée : admin OU accès limité à son propre profil
    """Admin : CRUD complet. Utilisateur standard : lecture/modification limitée à son profil."""  # Docstring décrivant la règle

    def has_permission(self, request, view):  # Vérifie l'accès global à la vue (avant d'atteindre un objet précis)
        if not request.user or not request.user.is_authenticated:  # Refuse si aucun utilisateur authentifié
            return False  # Accès interdit
        if view.action in ['list', 'create', 'destroy']:  # Lister, créer ou supprimer
            return request.user.is_staff  # Réservé aux admins
        return True  # Les autres actions sont autorisées ici (affinées au niveau objet)

    def has_object_permission(self, request, view, obj):  # Vérifie l'accès à un objet précis
        if request.user.is_staff:  # Un admin a tous les droits
            return True  # Accès autorisé
        if view.action in ['retrieve', 'partial_update', 'update', 'change_password', 'me']:  # Actions sur un profil
            return obj.pk == request.user.pk  # Autorisé seulement si l'objet est le propre profil de l'utilisateur
        return request.method in SAFE_METHODS and obj.pk == request.user.pk  # Sinon : lecture seule sur son propre profil
