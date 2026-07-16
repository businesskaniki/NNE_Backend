from django.contrib.auth import get_user_model
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase


class AuthAPITests(APITestCase):
    def test_user_can_register_and_receive_tokens(self):
        url = reverse('register')
        payload = {
            'email': 'jane@example.com',
            'username': 'jane',
            'password': 'StrongPass123',
            'password_confirm': 'StrongPass123',
        }

        response = self.client.post(url, payload, format='json')

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertIn('access', response.data)
        self.assertIn('refresh', response.data)
        self.assertTrue(get_user_model().objects.filter(email='jane@example.com').exists())

    def test_user_can_login_and_receive_tokens(self):
        user = get_user_model().objects.create_user(
            email='john@example.com',
            username='john',
            password='StrongPass123',
        )

        url = reverse('login')
        response = self.client.post(
            url,
            {'email': 'john@example.com', 'password': 'StrongPass123'},
            format='json',
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('access', response.data)
        self.assertIn('refresh', response.data)
        self.assertEqual(response.data['user']['email'], user.email)
