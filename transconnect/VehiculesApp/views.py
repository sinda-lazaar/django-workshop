from django.urls import reverse_lazy

from django.views.generic import (
    CreateView,
    DeleteView,
    ListView,
    UpdateView,
    DetailView,
)

from EntreprisesApp.mixins import (
    TransporteurRequisMixin
)

from .forms import VehiculeForm
from .models import Vehicule


# ==========================================================
# MIXIN : véhicules de mon entreprise
# ==========================================================

class VehiculesDeMonEntrepriseMixin:

    def get_queryset(self):

        return Vehicule.objects.filter(
            entreprise=self.request.user.entreprise
        )


# ==========================================================
# LISTE
# ==========================================================

class VehiculeListView(ListView):

    model = Vehicule

    template_name = "vehicules/list.html"

    context_object_name = "vehicules"


# ==========================================================
# DETAIL
# ==========================================================

class VehiculeDetailView(DetailView):

    model = Vehicule

    template_name = "vehicules/detail.html"

    context_object_name = "vehicule"


# ==========================================================
# CREATION
# ==========================================================

class VehiculeCreateView(
    TransporteurRequisMixin,
    CreateView
):

    model = Vehicule

    form_class = VehiculeForm

    template_name = "vehicules/form.html"

    success_url = reverse_lazy(
        "vehicules:list"
    )

    def form_valid(self, form):

        # L'entreprise vient du compte connecté.
        form.instance.entreprise = (
            self.request.user.entreprise
        )

        return super().form_valid(form)


# ==========================================================
# MODIFICATION
# ==========================================================

class VehiculeUpdateView(
    TransporteurRequisMixin,
    VehiculesDeMonEntrepriseMixin,
    UpdateView
):

    model = Vehicule

    form_class = VehiculeForm

    template_name = "vehicules/form.html"

    success_url = reverse_lazy(
        "vehicules:list"
    )


# ==========================================================
# SUPPRESSION
# ==========================================================

class VehiculeDeleteView(
    TransporteurRequisMixin,
    VehiculesDeMonEntrepriseMixin,
    DeleteView
):

    model = Vehicule

    template_name = "vehicules/confirm_delete.html"

    context_object_name = "vehicule"

    success_url = reverse_lazy(
        "vehicules:list"
    )