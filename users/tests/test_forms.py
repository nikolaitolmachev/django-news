from django.test import TestCase
from django.contrib.auth import get_user_model

from users.forms import RegisterUserForm, ProfileUserForm


User = get_user_model()


class RegisterFormTest(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.valid_data = {
            'username': 'newuser',
            'email': 'new@example.com',
            'first_name': 'John',
            'last_name': 'Doe',
            'password1': 'strongpass99',
            'password2': 'strongpass99',
        }

    def test_valid_registration(self):
        """Valid registration form passes validation."""
        form = RegisterUserForm(self.valid_data)
        self.assertTrue(form.is_valid(), msg=form.errors)

    def test_duplicate_email_rejected(self):
        """Duplicate email raises a validation error."""
        User.objects.create_user(username='existing', email='new@example.com', password='pass')
        form = RegisterUserForm(self.valid_data)
        self.assertFalse(form.is_valid())
        self.assertIn('email', form.errors)

    def test_duplicate_username_rejected(self):
        """Duplicate username raises a validation error."""
        User.objects.create_user(username='newuser', email='other@example.com', password='pass')
        form = RegisterUserForm(self.valid_data)
        self.assertFalse(form.is_valid())
        self.assertIn('username', form.errors)

    def test_passwords_mismatch(self):
        """Mismatched passwords fail validation."""
        data = {**self.valid_data, 'password2': 'different'}
        form = RegisterUserForm(data)
        self.assertFalse(form.is_valid())


class ProfileFormTest(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.user = User.objects.create_user(
            username='profileuser',
            email='profile@example.com',
            password='pass',
        )

    def test_profile_form_fields_disabled(self):
        """Username and email fields are disabled."""
        form = ProfileUserForm(instance=self.user)
        self.assertTrue(form.fields['username'].disabled)
        self.assertTrue(form.fields['email'].disabled)

    def test_profile_form_updates_name(self):
        """Profile form updates first and last name."""
        form = ProfileUserForm(
            {'username': 'profileuser', 'email': 'profile@example.com', 'first_name': 'Jane', 'last_name': 'Smith'},
            instance=self.user,
        )
        self.assertTrue(form.is_valid(), msg=form.errors)
        form.save()
        self.user.refresh_from_db()
        self.assertEqual(self.user.first_name, 'Jane')
        self.assertEqual(self.user.last_name, 'Smith')
