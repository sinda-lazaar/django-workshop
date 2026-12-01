from django.urls import reverse_lazy

from django.views.generic import (
    ListView,
    CreateView,
    UpdateView,
    DeleteView,
    DetailView,
)

from EntreprisesApp.mixins import (
    TransporteurRequisMixin
)

from ExpeditionsApp.models import Expedition

from .models import Offre
from .forms import OffreForm


# ==========================================================
# MIXIN : offres de mon entreprise
# ==========================================================

class OffresDeMonEntrepriseMixin:

    def get_queryset(self):

        return Offre.objects.filter(
            transporteur=self.request.user.entreprise
        )


# ==========================================================
# LISTE
# ==========================================================

class OffreListView(ListView):

    model = Offre

    template_name = "offres/list.html"

    context_object_name = "offres"


# ==========================================================
# CREATION
# ==========================================================

class OffreCreateView(
    TransporteurRequisMixin,
    CreateView
):

    model = Offre

    form_class = OffreForm

    template_name = "offres/form.html"

    success_url = reverse_lazy(
        "offres:list"
    )

    def get_form(self, form_class=None):

        form = super().get_form(
            form_class
        )

        # Le transporteur ne voit
        # que ses propres véhicules.
        form.fields[
            "vehicule"
        ].queryset = (
            self.request.user
            .entreprise
            .vehicules
            .all()
        )

        # Une nouvelle offre ne peut être
        # créée que pour une expédition publiée.
        form.fields[
            "expedition"
        ].queryset = Expedition.objects.filter(
            statut="publiee"
        )

        return form

    def form_valid(self, form):

        # Le transporteur vient du compte connecté.
        form.instance.transporteur = (
            self.request.user.entreprise
        )

        return super().form_valid(form)


# ==========================================================
# MODIFICATION
# ==========================================================

class OffreUpdateView(
    TransporteurRequisMixin,
    OffresDeMonEntrepriseMixin,
    UpdateView
):

    model = Offre

    form_class = OffreForm

    template_name = "offres/form.html"

    success_url = reverse_lazy(
        "offres:list"
    )

    def get_form(self, form_class=None):

        form = super().get_form(
            form_class
        )

        # Seulement les véhicules
        # du transporteur connecté.
        form.fields[
            "vehicule"
        ].queryset = (
            self.request.user
            .entreprise
            .vehicules
            .all()
        )

        form.fields[
            "expedition"
        ].queryset = Expedition.objects.all()

        return form


# ==========================================================
# SUPPRESSION
# ==========================================================

class OffreDeleteView(
    TransporteurRequisMixin,
    OffresDeMonEntrepriseMixin,
    DeleteView
):

    model = Offre

    template_name = "offres/confirm_delete.html"

    context_object_name = "offre"

    success_url = reverse_lazy(
        "offres:list"
    )


# ==========================================================
# DETAIL
# ==========================================================

class OffreDetailView(DetailView):

    model = Offre

    template_name = "offres/detail.html"

    context_object_name = "offre"