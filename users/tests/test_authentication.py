from django.test import TestCase
from django.contrib.auth import get_user_model
from django.urls import reverse


User = get_user_model()


class AuthenticationTest(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='securepass123',
        )
        cls.login_url = reverse('users:login')
        cls.logout_url = reverse('users:logout')

    def test_login_by_username(self):
        """Login with username succeeds."""
        response = self.client.post(self.login_url, {
            'username': 'testuser',
            'password': 'securepass123',
        })
        self.assertRedirects(response, reverse('home'))

    def test_login_by_email(self):
        """Login with email via EmailAuthBackend succeeds."""
        response = self.client.post(self.login_url, {
            'username': 'test@example.com',
            'password': 'securepass123',
        })
        self.assertRedirects(response, reverse('home'))

    def test_login_invalid_password(self):
        """Wrong password shows an error."""
        response = self.client.post(self.login_url, {
            'username': 'testuser',
            'password': 'wrongpassword',
        })
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Пожалуйста, введите правильные')

    def test_login_nonexistent_user(self):
        """Non-existent user shows an error."""
        response = self.client.post(self.login_url, {
            'username': 'nobody',
            'password': 'pass12345',
        })
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Пожалуйста, введите правильные')

    def test_logout_redirects(self):
        """Logout redirects to home page."""
        self.client.login(username='testuser', password='securepass123')
        response = self.client.post(self.logout_url)
        self.assertRedirects(response, reverse('home'))

    def test_logout_rejects_get_request(self):
        """Logout is available only through a POST request."""
        response = self.client.get(self.logout_url)
        self.assertEqual(response.status_code, 405)
