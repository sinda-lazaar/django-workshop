
from django.contrib import admin
from django.urls import include, path

from rest_framework.routers import DefaultRouter
from rest_framework.authtoken.views import obtain_auth_token

from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

from .views import index, homeWithName

from EntreprisesApp.views import InscriptionView
from EntreprisesApp.views_api import EntreprisesViewSet

from ExpeditionsApp.views_api import ExpeditionsViewSet
from VehiculesApp.views_api import VehiculesViewSet
from OffresApp.api_views import OffresViewSet


# ==================================================
# ROUTER API REST
# ==================================================

router = DefaultRouter()

router.register(
    "entreprises",
    EntreprisesViewSet,
    basename="api-entreprises"
)

router.register(
    "expeditions",
    ExpeditionsViewSet,
    basename="api-expeditions"
)

router.register(
    "vehicules",
    VehiculesViewSet,
    basename="api-vehicules"
)

router.register(
    "offres",
    OffresViewSet,
    basename="api-offres"
)


# ==================================================
# URLS
# ==================================================

urlpatterns = [

    # API REST
    path("api/", include(router.urls)),

    # TOKEN DRF
    path(
        "api/auth/token/",
        obtain_auth_token,
        name="api-token"
    ),

    # JWT
    path(
        "api/auth/jwt/",
        TokenObtainPairView.as_view(),
        name="api-jwt"
    ),

    # REFRESH JWT
    path(
        "api/auth/jwt/refresh/",
        TokenRefreshView.as_view(),
        name="api-jwt-refresh"
    ),

    # SESSION AUTHENTICATION
    path(
        "api-auth/",
        include("rest_framework.urls")
    ),

    # PAGE D'ACCUEIL
    path("", index, name="homepage"),

    path(
        "home/<str:nom>/",
        homeWithName,
        name="home"
    ),

    # ADMIN
    path("admin/", admin.site.urls),

    # COMPTES
    path(
        "comptes/inscription/",
        InscriptionView.as_view(),
        name="inscription"
    ),

    path(
        "comptes/",
        include("django.contrib.auth.urls")
    ),

    # APPLICATIONS
    path(
        "expeditions/",
        include("ExpeditionsApp.urls")
    ),

    path(
        "vehicules/",
        include("VehiculesApp.urls")
    ),

    path(
        "entreprises/",
        include("EntreprisesApp.urls")
    ),

    path(
        "offres/",
        include("OffresApp.urls")
    ),
]
