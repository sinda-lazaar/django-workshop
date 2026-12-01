
from rest_framework import permissions


class IsChargeur(permissions.BasePermission):
    """
    Autorise uniquement les utilisateurs
    ayant le rôle chargeur.
    """

    message = "Réservé aux chargeurs."

    def has_permission(self, request, view):

        return bool(
            request.user
            and request.user.is_authenticated
            and request.user.role == "chargeur"
        )


class IsTransporteur(permissions.BasePermission):
    """
    Autorise uniquement les utilisateurs
    ayant le rôle transporteur.
    """

    message = "Réservé aux transporteurs."

    def has_permission(self, request, view):

        return bool(
            request.user
            and request.user.is_authenticated
            and request.user.role == "transporteur"
        )


class IsOwnerEntrepriseOrAdmin(permissions.BasePermission):
    """
    Autorise le propriétaire de l'entreprise
    ou un administrateur.
    """

    message = "Vous n'êtes pas propriétaire de cette ressource."

    def has_object_permission(self, request, view, obj):

        user = request.user

        if not user or not user.is_authenticated:
            return False

        # Administrateur
        if user.role == "administrateur":
            return True

        # Lecture autorisée à tous les utilisateurs authentifiés.
        # Exception : consultation des offres d'une expédition.
        if (
            request.method in permissions.SAFE_METHODS
            and getattr(view, "action", None) != "offres"
        ):
            return True

        entreprise = getattr(user, "entreprise", None)

        if entreprise is None:
            return False

        # Pour Offre : propriétaire = transporteur.
        # Pour Expedition et Vehicule : propriétaire = entreprise.
        owner_field = getattr(
            view,
            "owner_field",
            "entreprise"
        )

        owner = getattr(obj, owner_field, None)

        return (
            owner is not None
            and owner.pk == entreprise.pk
        )
