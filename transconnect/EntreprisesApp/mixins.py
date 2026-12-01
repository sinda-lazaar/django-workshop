from django.contrib.auth.mixins import (
    LoginRequiredMixin,
    UserPassesTestMixin,
)


class TransporteurRequisMixin(
    LoginRequiredMixin,
    UserPassesTestMixin
):
    """
    Autorise uniquement les utilisateurs connectés
    dont l'entreprise est de type transporteur.
    """

    def test_func(self):

        entreprise = getattr(
            self.request.user,
            "entreprise",
            None
        )

        return (
            entreprise is not None
            and entreprise.type_entreprise == "transporteur"
        )


class ChargeurRequisMixin(
    LoginRequiredMixin,
    UserPassesTestMixin
):
    """
    Autorise uniquement les utilisateurs connectés
    dont l'entreprise est de type chargeur.
    """

    def test_func(self):

        entreprise = getattr(
            self.request.user,
            "entreprise",
            None
        )

        return (
            entreprise is not None
            and entreprise.type_entreprise == "chargeur"
        )