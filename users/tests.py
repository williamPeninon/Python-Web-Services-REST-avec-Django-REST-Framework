from django.contrib.auth.models import User
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase


class UserApiTests(APITestCase):
    def setUp(self):
        self.admin = User.objects.create_superuser(username='admin', email='admin@example.com', password='Admin12345!')
        self.user = User.objects.create_user(username='john', email='john@example.com', password='User12345!')

    def authenticate(self, username='admin', password='Admin12345!'):
        response = self.client.post(reverse('token_obtain_pair'), {'username': username, 'password': password}, format='json')
        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {response.data['access']}")

    def test_admin_can_list_users(self):
        self.authenticate()
        response = self.client.get('/api/users/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertGreaterEqual(len(response.data['results']) if 'results' in response.data else len(response.data), 2)

    def test_public_can_register(self):
        response = self.client.post('/api/auth/register/', {
            'username': 'alice',
            'email': 'alice@example.com',
            'password': 'Alice12345!',
            'password_confirm': 'Alice12345!'
        }, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['username'], 'alice')

    def test_standard_user_cannot_delete_another_user(self):
        self.authenticate('john', 'User12345!')
        response = self.client.delete(f'/api/users/{self.admin.id}/')
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)
