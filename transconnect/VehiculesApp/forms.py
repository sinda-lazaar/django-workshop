from django import forms

from .models import Vehicule


class VehiculeForm(forms.ModelForm):

    class Meta:

        model = Vehicule

        fields = [
            "immatriculation",
            "type_vehicule",
            "capacite_kg",
            "disponible",
        ]

        widgets = {

            "immatriculation": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Ex : 123 TU 4567"
                }
            ),

            "type_vehicule": forms.Select(
                attrs={
                    "class": "form-control"
                }
            ),

            "capacite_kg": forms.NumberInput(
                attrs={
                    "class": "form-control",
                    "min": "0"
                }
            ),

            "disponible": forms.CheckboxInput(
                attrs={
                    "class": "form-check-input"
                }
            ),
        }