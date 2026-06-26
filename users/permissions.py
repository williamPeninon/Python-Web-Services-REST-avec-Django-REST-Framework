from rest_framework.permissions import SAFE_METHODS, BasePermission


class IsAdminOrSelfReadOnly(BasePermission):
    """Admin : CRUD complet. Utilisateur standard : lecture/modification limitée à son profil."""

    def has_permission(self, request, view):
        if not request.user or not request.user.is_authenticated:
            return False
        if view.action in ['list', 'create', 'destroy']:
            return request.user.is_staff
        return True

    def has_object_permission(self, request, view, obj):
        if request.user.is_staff:
            return True
        if view.action in ['retrieve', 'partial_update', 'update', 'change_password', 'me']:
            return obj.pk == request.user.pk
        return request.method in SAFE_METHODS and obj.pk == request.user.pk
