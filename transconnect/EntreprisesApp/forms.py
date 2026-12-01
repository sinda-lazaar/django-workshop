from django import forms
from django.contrib.auth.forms import UserCreationForm

from .models import Entreprise, Utilisateur


class EntrepriseForm(forms.ModelForm):

    class Meta:

        model = Entreprise

        fields = [
            "raison_social",
            "matricule_fiscal",
            "type_entreprise",
            "adresse",
        ]

        widgets = {

            "raison_social": forms.TextInput(
                attrs={
                    "class": "form-control"
                }
            ),

            "matricule_fiscal": forms.TextInput(
                attrs={
                    "class": "form-control"
                }
            ),

            "type_entreprise": forms.Select(
                attrs={
                    "class": "form-control"
                }
            ),

            "adresse": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "rows": 3
                }
            ),
        }


class InscriptionForm(UserCreationForm):

    class Meta(UserCreationForm.Meta):

        model = Utilisateur

        fields = (
            "username",
            "email",
            "telephone",
        )

        widgets = {

            "username": forms.TextInput(
                attrs={
                    "class": "form-control"
                }
            ),

            "email": forms.EmailInput(
                attrs={
                    "class": "form-control"
                }
            ),

            "telephone": forms.TextInput(
                attrs={
                    "class": "form-control"
                }
            ),
        }

    def __init__(self, *args, **kwargs):

        super().__init__(*args, **kwargs)

        self.fields["password1"].widget.attrs.update({
            "class": "form-control"
        })

        self.fields["password2"].widget.attrs.update({
            "class": "form-control"
        })