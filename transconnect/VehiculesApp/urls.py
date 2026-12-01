from django.urls import path

from .views import (
    VehiculeCreateView,
    VehiculeListView,
    VehiculeUpdateView,
    VehiculeDeleteView,
    VehiculeDetailView,
)


app_name = "vehicules"


urlpatterns = [

    # Liste publique
    path(
        "list/",
        VehiculeListView.as_view(),
        name="list"
    ),

    # Création protégée
    path(
        "create/",
        VehiculeCreateView.as_view(),
        name="create"
    ),

    # Détail public
    path(
        "detail/<int:pk>/",
        VehiculeDetailView.as_view(),
        name="detail"
    ),

    # Modification protégée
    path(
        "update/<int:pk>/",
        VehiculeUpdateView.as_view(),
        name="update"
    ),

    # Suppression protégée
    path(
        "delete/<int:pk>/",
        VehiculeDeleteView.as_view(),
        name="delete"
    ),
]