from django.contrib.auth import login
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import redirect
from django.urls import reverse_lazy

from django.views.generic import (
    ListView,
    CreateView,
    UpdateView,
    DeleteView,
    DetailView,
)

from .forms import (
    EntrepriseForm,
    InscriptionForm,
)

from .models import Entreprise


# ==========================================================
# INSCRIPTION
# ==========================================================

class InscriptionView(CreateView):

    form_class = InscriptionForm

    template_name = "registration/inscription.html"

    success_url = reverse_lazy(
        "entreprises:create"
    )

    def form_valid(self, form):

        response = super().form_valid(form)

        # Connexion automatique après inscription
        login(
            self.request,
            self.object
        )

        return response


# ==========================================================
# ENTREPRISES
# ==========================================================

class EntrepriseListView(ListView):

    model = Entreprise

    template_name = "entreprises/list.html"

    context_object_name = "entreprises"


class EntrepriseCreateView(
    LoginRequiredMixin,
    CreateView
):

    model = Entreprise

    form_class = EntrepriseForm

    template_name = "entreprises/form.html"

    success_url = reverse_lazy(
        "expeditions:liste"
    )

    def dispatch(
        self,
        request,
        *args,
        **kwargs
    ):

        # Un utilisateur ne peut avoir qu'une entreprise
        if (
            request.user.is_authenticated
            and hasattr(request.user, "entreprise")
        ):
            return redirect(
                "expeditions:liste"
            )

        return super().dispatch(
            request,
            *args,
            **kwargs
        )

    def form_valid(self, form):

        # Le gérant est automatiquement
        # l'utilisateur connecté.
        form.instance.gerant = self.request.user

        return super().form_valid(form)


class EntrepriseUpdateView(
    LoginRequiredMixin,
    UpdateView
):

    model = Entreprise

    form_class = EntrepriseForm

    template_name = "entreprises/form.html"

    success_url = reverse_lazy(
        "entreprises:list"
    )

    def get_queryset(self):

        return Entreprise.objects.filter(
            gerant=self.request.user
        )


class EntrepriseDeleteView(
    LoginRequiredMixin,
    DeleteView
):

    model = Entreprise

    template_name = "entreprises/confirm_delete.html"

    context_object_name = "entreprise"

    success_url = reverse_lazy(
        "entreprises:list"
    )

    def get_queryset(self):

        return Entreprise.objects.filter(
            gerant=self.request.user
        )


class EntrepriseDetailView(
    DetailView
):

    model = Entreprise

    template_name = "entreprises/detail.html"

    context_object_name = "entreprise"