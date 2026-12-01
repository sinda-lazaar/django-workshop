from django import forms

from .models import Offre


class OffreForm(forms.ModelForm):

    class Meta:

        model = Offre

        fields = [
            "expedition",
            "vehicule",
            "prix",
            "delai_jours",
        ]

        widgets = {

            "expedition": forms.Select(
                attrs={
                    "class": "form-control"
                }
            ),

            "vehicule": forms.Select(
                attrs={
                    "class": "form-control"
                }
            ),

            "prix": forms.NumberInput(
                attrs={
                    "class": "form-control",
                    "step": "0.01",
                    "min": "0"
                }
            ),

            "delai_jours": forms.NumberInput(
                attrs={
                    "class": "form-control",
                    "min": "1"
                }
            ),
        }