
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from rest_framework.exceptions import PermissionDenied

from config.permissions import (
    IsTransporteur,
    IsOwnerEntrepriseOrAdmin,
)

from .models import Vehicule
from .serializers_api import VehiculeSerializer


class VehiculesViewSet(viewsets.ModelViewSet):

    queryset = Vehicule.objects.all()

    serializer_class = VehiculeSerializer

    permission_classes = [IsAuthenticated]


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
                "Vous devez être un transporteur lié à une entreprise."
            )

        serializer.save(
            entreprise=entreprise
        )
