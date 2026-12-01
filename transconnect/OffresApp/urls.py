from django.urls import path

from .views import (
    OffreListView,
    OffreCreateView,
    OffreUpdateView,
    OffreDeleteView,
    OffreDetailView,
)


app_name = "offres"


urlpatterns = [

    # Liste
    path(
        "",
        OffreListView.as_view(),
        name="list"
    ),

    # Création
    path(
        "create/",
        OffreCreateView.as_view(),
        name="create"
    ),

    # Modification
    path(
        "update/<int:pk>/",
        OffreUpdateView.as_view(),
        name="update"
    ),

    # Suppression
    path(
        "delete/<int:pk>/",
        OffreDeleteView.as_view(),
        name="delete"
    ),

    # Détail
    path(
        "detail/<int:pk>/",
        OffreDetailView.as_view(),
        name="detail"
    ),
]