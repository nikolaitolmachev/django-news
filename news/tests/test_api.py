from django.test import TestCase
from django.contrib.auth import get_user_model
from django.urls import reverse
from rest_framework.test import APIClient

from news.models import News, Category


User = get_user_model()


class NewsAPITest(TestCase):
    api: APIClient
    category: Category
    user: User
    staff: User
    news: News
    list_url: str
    detail_url: str

    @classmethod
    def setUpTestData(cls):
        cls.category = Category.objects.create(name='Technology', slug='tech')
        cls.user = User.objects.create_user(username='user', password='pass')
        cls.staff = User.objects.create_user(username='admin', password='pass', is_staff=True)
        cls.news = News.objects.create(
            title='API news', content='Content via API',
            category=cls.category, author=cls.user, is_published=True,
        )
        cls.list_url = reverse('api-list')
        cls.detail_url = reverse('api-detail', kwargs={'pk': cls.news.pk})

    def setUp(self):
        self.api = APIClient()

    # --- Read (public) ---

    def test_list_accessible_anonymous(self):
        """News list is accessible without authentication."""
        response = self.api.get(self.list_url)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data['count'], 1)

    def test_detail_accessible_anonymous(self):
        """News detail is accessible without authentication."""
        response = self.api.get(self.detail_url)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data['title'], 'API news')

    def test_draft_hidden_from_anonymous(self):
        """Anonymous users cannot retrieve unpublished news through the API."""
        draft = News.objects.create(
            title='Draft API news', content='Hidden content',
            category=self.category, author=self.user, is_published=False,
        )

        list_response = self.api.get(self.list_url)
        detail_response = self.api.get(
            reverse('api-detail', kwargs={'pk': draft.pk})
        )

        self.assertEqual(list_response.data['count'], 1)
        self.assertEqual(detail_response.status_code, 404)

    def test_author_can_retrieve_own_draft(self):
        """An author can access their own draft for further editing."""
        draft = News.objects.create(
            title='Author draft', content='Private content',
            category=self.category, author=self.user, is_published=False,
        )
        self.api.force_authenticate(user=self.user)

        response = self.api.get(
            reverse('api-detail', kwargs={'pk': draft.pk})
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data['title'], 'Author draft')

    # --- Create (staff only) ---

    def test_create_forbidden_anonymous(self):
        """Anonymous user cannot create news."""
        response = self.api.post(self.list_url, {
            'title': 'X', 'content': 'Y', 'category': self.category.pk,
        }, format='json')
        self.assertEqual(response.status_code, 401)

    def test_create_forbidden_regular_user(self):
        """Regular user cannot create news."""
        self.api.force_authenticate(user=self.user)
        response = self.api.post(self.list_url, {
            'title': 'X', 'content': 'Y', 'category': self.category.pk,
        }, format='json')
        self.assertEqual(response.status_code, 403)

    def test_create_allowed_staff(self):
        """Staff can create news."""
        self.api.force_authenticate(user=self.staff)
        response = self.api.post(self.list_url, {
            'title': 'New', 'content': 'Text', 'category': self.category.pk,
        }, format='json')
        self.assertEqual(response.status_code, 201)
        self.assertEqual(News.objects.count(), 2)
        self.assertEqual(
            News.objects.get(title='New').author,
            self.staff,
        )

    # --- Update (staff or author) ---

    def test_update_forbidden_regular_user(self):
        """Regular user cannot edit someone else's news."""
        other = User.objects.create_user(username='other', password='pass')
        self.api.force_authenticate(user=other)
        response = self.api.patch(self.detail_url, {'title': 'Hacked'}, format='json')
        self.assertEqual(response.status_code, 403)

    def test_update_allowed_author(self):
        """Author can edit their own news."""
        self.api.force_authenticate(user=self.user)
        response = self.api.patch(self.detail_url, {'title': 'Updated'}, format='json')
        self.assertEqual(response.status_code, 200)
        self.news.refresh_from_db()
        self.assertEqual(self.news.title, 'Updated')

    def test_update_allowed_staff(self):
        """Staff can edit any news."""
        self.api.force_authenticate(user=self.staff)
        response = self.api.patch(self.detail_url, {'title': 'Admin edit'}, format='json')
        self.assertEqual(response.status_code, 200)
        self.news.refresh_from_db()
        self.assertEqual(self.news.title, 'Admin edit')

    # --- Delete ---

    def test_delete_forbidden_for_other_user(self):
        """A user cannot delete another author's news item."""
        other = User.objects.create_user(username='other', password='pass')
        self.api.force_authenticate(user=other)

        response = self.api.delete(self.detail_url)

        self.assertEqual(response.status_code, 403)
        self.assertTrue(News.objects.filter(pk=self.news.pk).exists())

    def test_delete_allowed_for_author(self):
        """An author can delete their own news item."""
        self.api.force_authenticate(user=self.user)

        response = self.api.delete(self.detail_url)

        self.assertEqual(response.status_code, 204)
        self.assertFalse(News.objects.filter(pk=self.news.pk).exists())

    # --- Filtering and search ---

    def test_filter_by_category(self):
        """Filtering by category works."""
        cat2 = Category.objects.create(name='Science', slug='nauka')
        News.objects.create(title='Scientific', content='...', category=cat2, author=self.user, is_published=True)
        response = self.api.get(self.list_url, {'category': self.category.pk})
        self.assertEqual(response.data['count'], 1)
        self.assertEqual(response.data['results'][0]['title'], 'API news')

    def test_search(self):
        """Search by title works."""
        response = self.api.get(self.list_url, {'search': 'API news'})
        self.assertEqual(response.data['count'], 1)

    # --- Category action ---

    def test_category_action(self):
        """Category action returns the news category."""
        url = reverse('api-category', kwargs={'pk': self.news.pk})
        response = self.api.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data['name'], 'Technology')
        self.assertEqual(response.data['slug'], 'tech')
