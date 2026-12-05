from unittest.mock import patch

from django.test import TestCase
from django.urls import reverse
from django.contrib.auth import get_user_model
from model_bakery import baker

from accounts.tasks import send_password_changed_email_task


User = get_user_model()

class RegistrationTests(TestCase):
    def test_successful_registration(self):
        # Arrange
        data = {
            'email': 'test@example.com',
            'first_name': 'Test',
            'last_name': 'test',
            'password1': 'Password123!',
            'password2': 'Password123!',
        }

        # Act
        response = self.client.post(
            reverse('accounts:register'),
            data=data,
        )

        # Assert
        self.assertRedirects(response, reverse('accounts:login'))
        self.assertTrue(
            User.objects.filter(email=data['email']).exists()
        )

    def test_registration_with_duplicate_email(self):
        # Arrange
        User.objects.create_user(
            email='test@example.com',
            first_name='Test',
            last_name='test',
            password='Password123!'
        )
        data = {
            'email': 'test@example.com',
            'first_name': 'Test',
            'last_name': 'test',
            'password1': 'Password123!',
            'password2': 'Password123!',
        }

        # Act
        response = self.client.post(
            reverse('accounts:register'),
            data=data,
        )

        # Assert
        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            User.objects.filter(email=data['email']).count(), 1
        )
        self.assertIn('email', response.context['form'].errors)


class LoginTests(TestCase):
    def test_successful_login(self):
        # Arrange
        User.objects.create_user(
            email='test@example.com',
            first_name='Test',
            last_name='test',
            password='Password123!'
        )
        data = {
            'username': 'test@example.com',
            'password': 'Password123!'
        }

        # Act
        response = self.client.post(
            reverse('accounts:login'),
            data=data,
        )

        # Assert
        self.assertEqual(response.status_code, 302)
        self.assertTrue(response.wsgi_request.user.is_authenticated)

    def test_login_with_invalid_password(self):
        # Arrange
        User.objects.create_user(
            email='test@example.com',
            first_name='Test',
            last_name='test',
            password='Password123!'
        )
        data = {
            'username': 'test@example.com',
            'password': 'invalid_password'
        }

        # Act
        response = self.client.post(
            reverse('accounts:login'),
            data=data,
        )

        # Assert
        self.assertEqual(response.status_code, 200)
        self.assertFalse(response.wsgi_request.user.is_authenticated)


class ProfileTests(TestCase):
    def test_unauthenticated_user_cannot_access_profile(self):
        # Arrange
        url = reverse('accounts:profile-details')

        # Act
        response = self.client.get(url)

        # Assert
        self.assertRedirects(
            response, f"{reverse('accounts:login')}?next={url}"
        )

    def test_authenticated_user_can_access_profile(self):
        # Arrange
        user = User.objects.create_user(
            email='test@example.com',
            first_name='Test',
            last_name='test',
            password='Password123!'
        )
        self.client.force_login(user)

        # Act
        response = self.client.get(
            reverse('accounts:profile-details')
        )

        # Assert
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.context['profile'], user)


class AccountTaskTests(TestCase):
    @patch('accounts.tasks.send_password_changed_email')
    def test_password_changed_email_task(self, mock_email):
        # Arrange
        user = baker.make(User)

        # Act
        send_password_changed_email_task(user.pk)

        # Assert
        mock_email.assert_called_once_with(user)