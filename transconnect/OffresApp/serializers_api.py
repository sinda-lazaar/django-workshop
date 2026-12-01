
from rest_framework import serializers

from .models import Offre


class OffreSerializer(serializers.ModelSerializer):

    class Meta:

        model = Offre

        fields = [
            "id",
            "prix",
            "date_proposition",
            "delai_jours",
            "statut",
            "transporteur",
            "expedition",
            "vehicule",
            "created_at",
            "updated_at",
        ]

        read_only_fields = [
            "id",
            "date_proposition",
            "statut",
            "transporteur",
            "created_at",
            "updated_at",
        ]


    # VERIFICATION DU VEHICULE

    def validate_vehicule(self, vehicule):

        request = self.context.get("request")

        if request and request.user.is_authenticated:

            entreprise = getattr(
                request.user,
                "entreprise",
                None
            )

            if entreprise is None:

                raise serializers.ValidationError(
                    "Votre compte n'est associé à aucune entreprise."
                )

            if vehicule.entreprise_id != entreprise.pk:

                raise serializers.ValidationError(
                    "Le véhicule doit appartenir à votre entreprise."
                )

        return vehicule
