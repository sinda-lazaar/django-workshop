from django import forms

from .models import Expedition


class ExpeditionForm(forms.ModelForm):

    class Meta:

        model = Expedition

        fields = [
            "ville_depart",
            "ville_arrive",
            "poids_kg",
            "date_souhaitee",
            "description",
        ]

        widgets = {

            "ville_depart": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Ville de départ"
                }
            ),

            "ville_arrive": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Ville d'arrivée"
                }
            ),

            "poids_kg": forms.NumberInput(
                attrs={
                    "class": "form-control",
                    "step": "0.01",
                    "min": "0"
                }
            ),

            "date_souhaitee": forms.DateInput(
                attrs={
                    "class": "form-control",
                    "type": "date"
                }
            ),

            "description": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "rows": 4,
                    "placeholder": "Description de l'expédition"
                }
            ),
        }