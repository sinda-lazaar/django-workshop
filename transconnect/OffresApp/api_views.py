
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from rest_framework.exceptions import PermissionDenied

from config.permissions import (
    IsTransporteur,
    IsOwnerEntrepriseOrAdmin,
)

from .models import Offre
from .serializers_api import OffreSerializer


class OffresViewSet(viewsets.ModelViewSet):

    serializer_class = OffreSerializer

    permission_classes = [IsAuthenticated]

    # Pour Offre, le champ propriétaire est transporteur.
    owner_field = "transporteur"


    # FILTRAGE DES OFFRES

    def get_queryset(self):

        user = self.request.user

        queryset = Offre.objects.select_related(
            "transporteur",
            "expedition",
            "expedition__entreprise",
            "vehicule"
        ).order_by("-created_at")


        # ADMINISTRATEUR : TOUTES LES OFFRES

        if user.role == "administrateur":

            return queryset


        entreprise = getattr(
            user,
            "entreprise",
            None
        )

        if entreprise is None:

            return queryset.none()


        # TRANSPORTEUR : SES PROPRES OFFRES

        if user.role == "transporteur":

            return queryset.filter(
                transporteur=entreprise
            )


        # CHARGEUR : OFFRES DE SES EXPEDITIONS

        if user.role == "chargeur":

            return queryset.filter(
                expedition__entreprise=entreprise
            )


        return queryset.none()


    # PERMISSIONS

    def get_permissions(self):

        if self.action == "create":

            return [
                IsAuthenticated(),
                IsTransporteur(),
            ]


        if self.action in [
            "update",
            "partial_update",
            "destroy",
        ]:

            return [
                IsAuthenticated(),
                IsOwnerEntrepriseOrAdmin(),
            ]


        return [
            IsAuthenticated()
        ]


    # CREATION SECURISEE

    def perform_create(self, serializer):

        entreprise = getattr(
            self.request.user,
            "entreprise",
            None
        )

        if (
            entreprise is None
            or entreprise.type_entreprise != "transporteur"
        ):

            raise PermissionDenied(
                "Vous devez être un transporteur."
            )

        serializer.save(
            transporteur=entreprise
        )
