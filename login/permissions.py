from rest_framework.permissions import BasePermission


class EstAdmin(BasePermission):
    """Autorise uniquement les comptes dont le role est ADMIN."""

    message = "Reserve aux administrateurs."

    def has_permission(self, request, view):
        return bool(request.user and request.user.is_authenticated and request.user.est_admin)


class EstEmploye(BasePermission):
    """Autorise tout compte connecte et actif."""

    message = "Compte employe requis."

    def has_permission(self, request, view):
        return bool(request.user and request.user.is_authenticated and request.user.is_active)
