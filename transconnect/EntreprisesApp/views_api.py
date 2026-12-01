
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated

from .models import Entreprise
from .serializers_api import EntrepriseSerializer


class EntreprisesViewSet(viewsets.ReadOnlyModelViewSet):

    queryset = Entreprise.objects.all().order_by("raison_social")

    serializer_class = EntrepriseSerializer

    permission_classes = [IsAuthenticated]
