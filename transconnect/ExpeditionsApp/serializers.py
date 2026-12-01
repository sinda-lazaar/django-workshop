
from rest_framework import serializers

from .models import Expedition


class ExpeditionSerializer(serializers.ModelSerializer):

    class Meta:

        model = Expedition

        fields = [
            "id",
            "reference",
            "ville_depart",
            "ville_arrive",
            "date_souhaitee",
            "poids_kg",
            "description",
            "statut",
            "entreprise",
            "created_at",
            "updated_at",
        ]

        read_only_fields = [
            "id",
            "reference",
            "statut",
            "entreprise",
            "created_at",
            "updated_at",
        ]
