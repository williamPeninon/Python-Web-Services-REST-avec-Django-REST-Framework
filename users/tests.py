from django.contrib.auth.models import User  # Modèle User natif de Django
from django.urls import reverse  # Génère une URL à partir du nom d'une route
from rest_framework import status  # Codes de statut HTTP lisibles
from rest_framework.test import APITestCase  # Classe de test spécialisée pour les APIs DRF


class UserApiTests(APITestCase):  # Suite de tests de l'API utilisateurs
    def setUp(self):  # Préparation exécutée avant chaque test
        self.admin = User.objects.create_superuser(username='admin', email='admin@example.com', password='Admin12345!')  # Crée un compte admin
        self.user = User.objects.create_user(username='john', email='john@example.com', password='User12345!')  # Crée un compte utilisateur standard

    def authenticate(self, username='admin', password='Admin12345!'):  # Utilitaire pour s'authentifier via JWT
        response = self.client.post(reverse('token_obtain_pair'), {'username': username, 'password': password}, format='json')  # Demande un token
        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {response.data['access']}")  # Ajoute le token aux en-têtes des requêtes suivantes

    def test_admin_can_list_users(self):  # Vérifie qu'un admin peut lister les utilisateurs
        self.authenticate()  # Se connecte en tant qu'admin
        response = self.client.get('/api/users/')  # Appelle l'endpoint de liste
        self.assertEqual(response.status_code, status.HTTP_200_OK)  # Attend un statut 200 OK
        self.assertGreaterEqual(len(response.data['results']) if 'results' in response.data else len(response.data), 2)  # Attend au moins 2 utilisateurs (avec ou sans pagination)

    def test_public_can_register(self):  # Vérifie que l'inscription publique fonctionne
        response = self.client.post('/api/auth/register/', {  # Appelle l'endpoint d'inscription
            'username': 'alice',  # Nom d'utilisateur choisi
            'email': 'alice@example.com',  # Email fourni
            'password': 'Alice12345!',  # Mot de passe
            'password_confirm': 'Alice12345!'  # Confirmation du mot de passe
        }, format='json')  # Envoie les données au format JSON
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)  # Attend un statut 201 Created
        self.assertEqual(response.data['username'], 'alice')  # Vérifie que l'utilisateur renvoyé est bien "alice"

    def test_standard_user_cannot_delete_another_user(self):  # Vérifie qu'un utilisateur standard ne peut pas supprimer un autre compte
        self.authenticate('john', 'User12345!')  # Se connecte en tant qu'utilisateur standard
        response = self.client.delete(f'/api/users/{self.admin.id}/')  # Tente de supprimer le compte admin
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)  # Attend un refus 403 Forbidden
