
from datetime import date, timedelta

from django.test import TestCase
from rest_framework.test import APIClient

from EntreprisesApp.models import Utilisateur, Entreprise
from ExpeditionsApp.models import Expedition
from VehiculesApp.models import Vehicule
from OffresApp.models import Offre


class TransConnectAPISecurityTests(TestCase):

    def setUp(self):

        self.client = APIClient()

        # ==========================================
        # UTILISATEURS
        # ==========================================

        self.chargeur_a = Utilisateur.objects.create_user(
            username="chargeur_a",
            email="chargeur_a@gmail.com",
            password="Test12345!",
            telephone="11111111",
            role="chargeur"
        )

        self.chargeur_b = Utilisateur.objects.create_user(
            username="chargeur_b",
            email="chargeur_b@gmail.com",
            password="Test12345!",
            telephone="22222222",
            role="chargeur"
        )

        self.transporteur_a = Utilisateur.objects.create_user(
            username="transporteur_a",
            email="transporteur_a@gmail.com",
            password="Test12345!",
            telephone="33333333",
            role="transporteur"
        )

        self.transporteur_b = Utilisateur.objects.create_user(
            username="transporteur_b",
            email="transporteur_b@gmail.com",
            password="Test12345!",
            telephone="44444444",
            role="transporteur"
        )

        self.admin_a = Utilisateur.objects.create_user(
            username="admin_a",
            email="admin_a@gmail.com",
            password="Test12345!",
            telephone="55555555",
            role="administrateur",
            is_staff=True
        )

        # ==========================================
        # ENTREPRISES
        # ==========================================

        self.entreprise_chargeur_a = Entreprise.objects.create(
            raison_social="Chargeur A",
            matricule_fiscal="1234567AAM001",
            type_entreprise="chargeur",
            adresse="Adresse de test chargeur A suffisamment longue",
            gerant=self.chargeur_a
        )

        self.entreprise_chargeur_b = Entreprise.objects.create(
            raison_social="Chargeur B",
            matricule_fiscal="1234568AAM002",
            type_entreprise="chargeur",
            adresse="Adresse de test chargeur B suffisamment longue",
            gerant=self.chargeur_b
        )

        self.entreprise_transporteur_a = Entreprise.objects.create(
            raison_social="Transporteur A",
            matricule_fiscal="1234569AAM003",
            type_entreprise="transporteur",
            adresse="Adresse de test transporteur A suffisamment longue",
            gerant=self.transporteur_a
        )

        self.entreprise_transporteur_b = Entreprise.objects.create(
            raison_social="Transporteur B",
            matricule_fiscal="1234570AAM004",
            type_entreprise="transporteur",
            adresse="Adresse de test transporteur B suffisamment longue",
            gerant=self.transporteur_b
        )

        # ==========================================
        # EXPEDITIONS
        # ==========================================

        self.expedition_a = Expedition.objects.create(
            ville_depart="Tunis",
            ville_arrive="Sousse",
            date_souhaitee=date.today() + timedelta(days=10),
            poids_kg=5000,
            description="Expedition appartenant au chargeur A",
            entreprise=self.entreprise_chargeur_a
        )

        self.expedition_b = Expedition.objects.create(
            ville_depart="Sfax",
            ville_arrive="Tunis",
            date_souhaitee=date.today() + timedelta(days=15),
            poids_kg=5000,
            description="Expedition appartenant au chargeur B",
            entreprise=self.entreprise_chargeur_b
        )

        # ==========================================
        # VEHICULES
        # ==========================================

        self.vehicule_a = Vehicule.objects.create(
            immatriculation="TEST000001",
            type_vehicule="camion_porteur",
            capacite_kg=10000,
            disponible=True,
            entreprise=self.entreprise_transporteur_a
        )

        self.vehicule_b = Vehicule.objects.create(
            immatriculation="TEST000002",
            type_vehicule="camion_porteur",
            capacite_kg=10000,
            disponible=True,
            entreprise=self.entreprise_transporteur_b
        )

        # ==========================================
        # OFFRES
        # ==========================================

        self.offre_a = Offre.objects.create(
            prix=500,
            delai_jours=3,
            transporteur=self.entreprise_transporteur_a,
            expedition=self.expedition_a,
            vehicule=self.vehicule_a
        )

        self.offre_b = Offre.objects.create(
            prix=600,
            delai_jours=4,
            transporteur=self.entreprise_transporteur_b,
            expedition=self.expedition_a,
            vehicule=self.vehicule_b
        )

    # ==========================================
    # AUTHENTIFICATION : 401
    # ==========================================

    def test_01_anonymous_cannot_access_expeditions(self):

        response = self.client.get("/api/expeditions/")

        self.assertEqual(response.status_code, 401)

    def test_02_anonymous_cannot_access_entreprises(self):

        response = self.client.get("/api/entreprises/")

        self.assertEqual(response.status_code, 401)

    # ==========================================
    # EXPEDITIONS
    # ==========================================

    def test_03_transporteur_cannot_create_expedition(self):

        self.client.force_authenticate(
            user=self.transporteur_a
        )

        response = self.client.post(
            "/api/expeditions/",
            {
                "ville_depart": "Tunis",
                "ville_arrive": "Sousse",
                "date_souhaitee": str(date.today() + timedelta(days=10)),
                "poids_kg": "1000",
                "description": "Test securite",
            },
            format="json"
        )

        self.assertEqual(response.status_code, 403)

    def test_04_chargeur_can_create_own_expedition(self):

        self.client.force_authenticate(
            user=self.chargeur_a
        )

        response = self.client.post(
            "/api/expeditions/",
            {
                "ville_depart": "Tunis",
                "ville_arrive": "Sousse",
                "date_souhaitee": str(date.today() + timedelta(days=10)),
                "poids_kg": "1000",
                "description": "Nouvelle expedition",
                "entreprise": self.entreprise_chargeur_b.pk
            },
            format="json"
        )

        self.assertEqual(response.status_code, 201)

        nouvelle_expedition = Expedition.objects.get(
            description="Nouvelle expedition"
        )

        self.assertEqual(
            nouvelle_expedition.entreprise,
            self.entreprise_chargeur_a
        )

    def test_05_chargeur_cannot_modify_other_company_expedition(self):

        self.client.force_authenticate(
            user=self.chargeur_a
        )

        response = self.client.patch(
            f"/api/expeditions/{self.expedition_b.pk}/",
            {"ville_arrive": "Gabes"},
            format="json"
        )

        self.assertEqual(response.status_code, 403)

    def test_06_chargeur_can_modify_own_expedition(self):

        self.client.force_authenticate(
            user=self.chargeur_a
        )

        response = self.client.patch(
            f"/api/expeditions/{self.expedition_a.pk}/",
            {"ville_arrive": "Monastir"},
            format="json"
        )

        self.assertEqual(response.status_code, 200)

    def test_07_transporteur_cannot_delete_expedition(self):

        self.client.force_authenticate(
            user=self.transporteur_a
        )

        response = self.client.delete(
            f"/api/expeditions/{self.expedition_a.pk}/"
        )

        self.assertEqual(response.status_code, 403)

    def test_08_admin_can_delete_expedition(self):

        self.client.force_authenticate(
            user=self.admin_a
        )

        response = self.client.delete(
            f"/api/expeditions/{self.expedition_b.pk}/"
        )

        self.assertEqual(response.status_code, 204)

    # ==========================================
    # VEHICULES
    # ==========================================

    def test_09_chargeur_cannot_create_vehicle(self):

        self.client.force_authenticate(
            user=self.chargeur_a
        )

        response = self.client.post(
            "/api/vehicules/",
            {
                "immatriculation": "TEST000003",
                "type_vehicule": "camion_porteur",
                "capacite_kg": 10000,
                "disponible": True,
            },
            format="json"
        )

        self.assertEqual(response.status_code, 403)

    def test_10_transporteur_can_create_own_vehicle(self):

        self.client.force_authenticate(
            user=self.transporteur_a
        )

        response = self.client.post(
            "/api/vehicules/",
            {
                "immatriculation": "TEST000003",
                "type_vehicule": "camion_porteur",
                "capacite_kg": 10000,
                "disponible": True,
                "entreprise": self.entreprise_transporteur_b.pk
            },
            format="json"
        )

        self.assertEqual(response.status_code, 201)

        vehicule = Vehicule.objects.get(
            immatriculation="TEST000003"
        )

        self.assertEqual(
            vehicule.entreprise,
            self.entreprise_transporteur_a
        )

    def test_11_transporteur_cannot_modify_other_vehicle(self):

        self.client.force_authenticate(
            user=self.transporteur_a
        )

        response = self.client.patch(
            f"/api/vehicules/{self.vehicule_b.pk}/",
            {"capacite_kg": 12000},
            format="json"
        )

        self.assertEqual(response.status_code, 403)

    def test_12_transporteur_can_modify_own_vehicle(self):

        self.client.force_authenticate(
            user=self.transporteur_a
        )

        response = self.client.patch(
            f"/api/vehicules/{self.vehicule_a.pk}/",
            {"capacite_kg": 12000},
            format="json"
        )

        self.assertEqual(response.status_code, 200)

    # ==========================================
    # OFFRES
    # ==========================================

    def test_13_chargeur_cannot_create_offer(self):

        self.client.force_authenticate(
            user=self.chargeur_a
        )

        response = self.client.post(
            "/api/offres/",
            {
                "prix": "700",
                "delai_jours": 3,
                "expedition": self.expedition_a.pk,
                "vehicule": self.vehicule_a.pk,
            },
            format="json"
        )

        self.assertEqual(response.status_code, 403)

    def test_14_transporteur_sees_only_own_offers(self):

        self.client.force_authenticate(
            user=self.transporteur_a
        )

        response = self.client.get("/api/offres/")

        self.assertEqual(response.status_code, 200)

        results = response.data["results"]

        self.assertEqual(len(results), 1)

        self.assertEqual(
            results[0]["id"],
            self.offre_a.pk
        )

    def test_15_chargeur_sees_only_offers_for_own_expeditions(self):

        self.client.force_authenticate(
            user=self.chargeur_a
        )

        response = self.client.get("/api/offres/")

        self.assertEqual(response.status_code, 200)

        results = response.data["results"]

        self.assertEqual(len(results), 2)

        self.assertTrue(
            all(
                offre["expedition"] == self.expedition_a.pk
                for offre in results
            )
        )

    def test_16_admin_sees_all_offers(self):

        self.client.force_authenticate(
            user=self.admin_a
        )

        response = self.client.get("/api/offres/")

        self.assertEqual(response.status_code, 200)

        self.assertEqual(
            len(response.data["results"]),
            2
        )

    def test_17_transporteur_cannot_see_competitors_offers_endpoint(self):

        self.client.force_authenticate(
            user=self.transporteur_a
        )

        response = self.client.get(
            f"/api/expeditions/{self.expedition_a.pk}/offres/"
        )

        self.assertEqual(response.status_code, 403)

    def test_18_chargeur_owner_can_see_expedition_offers(self):

        self.client.force_authenticate(
            user=self.chargeur_a
        )

        response = self.client.get(
            f"/api/expeditions/{self.expedition_a.pk}/offres/"
        )

        self.assertEqual(response.status_code, 200)

        self.assertEqual(len(response.data), 2)

    # ==========================================
    # ENTREPRISES : LECTURE SEULE
    # ==========================================

    def test_19_authenticated_user_can_read_companies(self):

        self.client.force_authenticate(
            user=self.chargeur_a
        )

        response = self.client.get("/api/entreprises/")

        self.assertEqual(response.status_code, 200)

    def test_20_cannot_create_company_through_api(self):

        self.client.force_authenticate(
            user=self.admin_a
        )

        response = self.client.post(
            "/api/entreprises/",
            {
                "raison_social": "Nouvelle entreprise",
                "matricule_fiscal": "1234571AAM005",
                "type_entreprise": "chargeur",
                "adresse": "Adresse de test suffisamment longue",
                "gerant": self.admin_a.user_id
            },
            format="json"
        )

        self.assertEqual(response.status_code, 405)

    def test_21_cannot_modify_company_through_api(self):

        self.client.force_authenticate(
            user=self.admin_a
        )

        response = self.client.patch(
            f"/api/entreprises/{self.entreprise_chargeur_a.pk}/",
            {"raison_social": "Modification interdite"},
            format="json"
        )

        self.assertEqual(response.status_code, 405)

    def test_22_cannot_delete_company_through_api(self):

        self.client.force_authenticate(
            user=self.admin_a
        )

        response = self.client.delete(
            f"/api/entreprises/{self.entreprise_chargeur_a.pk}/"
        )
        self.assertEqual(response.status_code, 405)
def test_invalid_token_returns_401(self):

    self.client.credentials(
        HTTP_AUTHORIZATION="Token abc"
    )

    response = self.client.get("/api/expeditions/")

    self.assertEqual(response.status_code, 401)
