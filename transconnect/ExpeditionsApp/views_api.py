
from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.exceptions import PermissionDenied

from config.permissions import (
    IsChargeur,
    IsOwnerEntrepriseOrAdmin,
)

from .models import Expedition
from .serializers import ExpeditionSerializer


class ExpeditionsViewSet(viewsets.ModelViewSet):

    queryset = Expedition.objects.all()

    serializer_class = ExpeditionSerializer

    permission_classes = [IsAuthenticated]


    # PERMISSIONS

    def get_permissions(self):

        if self.action == "create":

            return [
                IsAuthenticated(),
                IsChargeur(),
            ]

        if self.action in [
            "update",
            "partial_update",
            "destroy",
            "offres",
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
            or entreprise.type_entreprise != "chargeur"
        ):

            raise PermissionDenied(
                "Vous devez être un chargeur lié à une entreprise."
            )

        serializer.save(
            entreprise=entreprise
        )


    # CONSULTER LES OFFRES D'UNE EXPEDITION

    @action(
        detail=True,
        methods=["get"],
        url_path="offres"
    )

    def offres(self, request, pk=None):

        expedition = self.get_object()

        offres = expedition.offres.select_related(
            "transporteur",
            "vehicule",
            "expedition"
        ).all()

        from OffresApp.serializers_api import OffreSerializer

        serializer = OffreSerializer(
            offres,
            many=True,
            context={"request": request}
        )

        return Response(serializer.data)
