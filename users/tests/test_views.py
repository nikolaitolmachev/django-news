from django.test import TestCase
from django.contrib.auth import get_user_model
from django.urls import reverse


User = get_user_model()


class UserViewsTest(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.user = User.objects.create_user(
            username='viewuser',
            email='view@example.com',
            password='testpass123',
            first_name='John',
        )
        cls.register_url = reverse('users:register')
        cls.profile_url = reverse('users:profile')
        cls.password_change_url = reverse('users:password_change')

    # --- Registration ---

    def test_register_page_accessible(self):
        """Registration page is accessible."""
        response = self.client.get(self.register_url)
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'users/register.html')

    def test_register_creates_user(self):
        """Successful registration creates a user and redirects to login."""
        response = self.client.post(self.register_url, {
            'username': 'freshuser',
            'email': 'fresh@example.com',
            'first_name': 'Alice',
            'last_name': 'Brown',
            'password1': 'complexpass42',
            'password2': 'complexpass42',
        })
        self.assertRedirects(response, reverse('users:register_done'))
        self.assertTrue(
            User.objects.filter(username='freshuser').exists(),
            "User was not created",
        )

    def test_register_done_page_accessible(self):
        """Registration completion page is accessible."""
        response = self.client.get(reverse('users:register_done'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'users/register_done.html')

    # --- Profile ---

    def test_profile_redirects_anonymous(self):
        """Anonymous user is redirected from the profile page."""
        response = self.client.get(self.profile_url)
        self.assertEqual(response.status_code, 302)

    def test_profile_accessible_authenticated(self):
        """Authenticated user can view their profile."""
        self.client.login(username='viewuser', password='testpass123')
        response = self.client.get(self.profile_url)
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'users/profile.html')

    def test_profile_edit(self):
        """Editing profile updates the first name."""
        self.client.login(username='viewuser', password='testpass123')
        response = self.client.post(self.profile_url, {
            'username': 'viewuser',
            'email': 'view@example.com',
            'first_name': 'Peter',
            'last_name': 'Newman',
        })
        self.assertRedirects(response, self.profile_url)
        self.user.refresh_from_db()
        self.assertEqual(self.user.first_name, 'Peter')

    # --- Password change ---

    def test_password_change_accessible(self):
        """Password change page is accessible to authenticated users."""
        self.client.login(username='viewuser', password='testpass123')
        response = self.client.get(self.password_change_url)
        self.assertEqual(response.status_code, 200)

    def test_password_change_redirects_anonymous(self):
        """Anonymous user cannot access the password change page."""
        response = self.client.get(self.password_change_url)
        self.assertEqual(response.status_code, 302)

    def test_password_change_success(self):
        """Successful password change allows login with the new password."""
        self.client.login(username='viewuser', password='testpass123')
        response = self.client.post(self.password_change_url, {
            'old_password': 'testpass123',
            'new_password1': 'NewPass!234',
            'new_password2': 'NewPass!234',
        })
        self.assertRedirects(response, reverse('users:password_change_done'))
        # Verify new password works
        self.client.logout()
        login_ok = self.client.login(username='viewuser', password='NewPass!234')
        self.assertTrue(login_ok)
