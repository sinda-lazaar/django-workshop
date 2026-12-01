from django.urls import reverse_lazy

from django.views.generic import (
    ListView,
    CreateView,
    UpdateView,
    DeleteView,
    DetailView,
)

from EntreprisesApp.mixins import ChargeurRequisMixin

from .models import Expedition
from .forms import ExpeditionForm


# ==========================================================
# MIXIN
# EXPÉDITIONS DE MON ENTREPRISE
# ==========================================================

class ExpeditionsDeMonEntrepriseMixin:

    def get_queryset(self):

        return Expedition.objects.filter(
            entreprise=self.request.user.entreprise
        )


# ==========================================================
# LISTE DES EXPÉDITIONS
# CONSULTATION PUBLIQUE
# ==========================================================

class ListeViewExpedition(ListView):

    model = Expedition

    template_name = "expeditions/liste.html"

    context_object_name = "expeditions"

    def get_queryset(self):

        return (
            Expedition.objects
            .select_related("entreprise")
            .order_by("-created_at")
        )


# ==========================================================
# DÉTAIL D'UNE EXPÉDITION
# CONSULTATION PUBLIQUE
# ==========================================================

class ExpeditionDetailView(DetailView):

    model = Expedition

    template_name = "expeditions/detail.html"

    context_object_name = "expedition"

    slug_field = "reference"

    slug_url_kwarg = "reference"

    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        context["offres"] = (
            self.object.offres
            .select_related(
                "transporteur",
                "vehicule"
            )
            .order_by("-date_proposition")
        )

        return context


# ==========================================================
# CRÉATION
# UNIQUEMENT POUR UN CHARGEUR CONNECTÉ
# ==========================================================

class ExpeditionCreateView(
    ChargeurRequisMixin,
    CreateView
):

    model = Expedition

    form_class = ExpeditionForm

    template_name = "expeditions/form.html"

    success_url = reverse_lazy(
        "expeditions:crud_list"
    )

    def form_valid(self, form):

        # L'entreprise est automatiquement
        # récupérée depuis l'utilisateur connecté.

        form.instance.entreprise = (
            self.request.user.entreprise
        )

        return super().form_valid(form)


# ==========================================================
# MODIFICATION
# UNIQUEMENT POUR LE PROPRIÉTAIRE
# ==========================================================

class ExpeditionUpdateView(
    ChargeurRequisMixin,
    ExpeditionsDeMonEntrepriseMixin,
    UpdateView
):

    model = Expedition

    form_class = ExpeditionForm

    template_name = "expeditions/form.html"

    success_url = reverse_lazy(
        "expeditions:crud_list"
    )


# ==========================================================
# SUPPRESSION
# UNIQUEMENT POUR LE PROPRIÉTAIRE
# ==========================================================

class ExpeditionDeleteView(
    ChargeurRequisMixin,
    ExpeditionsDeMonEntrepriseMixin,
    DeleteView
):

    model = Expedition

    template_name = "expeditions/confirm_delete.html"

    context_object_name = "expedition"

    success_url = reverse_lazy(
        "expeditions:crud_list"
    )