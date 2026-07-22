from django.test import TestCase
from django.contrib.auth import get_user_model
from django.urls import reverse

from news.models import News, Category, TagPost


User = get_user_model()


class NewsViewsTest(TestCase):
    user: User
    staff_user: User
    category: Category
    published_news: News
    draft_news: News

    @classmethod
    def setUpTestData(cls):
        cls.user = User.objects.create_user(username='author', password='testpass')
        cls.staff_user = User.objects.create_user(username='editor', password='testpass', is_staff=True)
        # Grant staff user permission to add news
        from django.contrib.auth.models import Permission
        from django.contrib.contenttypes.models import ContentType
        content_type = ContentType.objects.get_for_model(News)
        add_permission = Permission.objects.get(
            codename='add_news', content_type=content_type
        )
        change_permission = Permission.objects.get(
            codename='change_news', content_type=content_type
        )
        cls.staff_user.user_permissions.add(add_permission, change_permission)
        cls.category = Category.objects.create(name='Sports', slug='sport')
        cls.published_news = News.objects.create(
            title='Published', content='Content', category=cls.category,
            author=cls.user, is_published=True,
        )
        cls.draft_news = News.objects.create(
            title='Draft', content='Hidden', category=cls.category,
            author=cls.user, is_published=False,
        )

    # --- Home page ---

    def test_home_page_accessible(self):
        """Home page is accessible without authentication."""
        response = self.client.get(reverse('home'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'news/index.html')

    def test_home_page_shows_only_published(self):
        """Home page shows only published news."""
        response = self.client.get(reverse('home'))
        self.assertContains(response, 'Published')
        self.assertNotContains(response, 'Draft')

    # --- Detail page ---

    def test_detail_page_accessible(self):
        """News detail page is accessible."""
        response = self.client.get(self.published_news.get_absolute_url())
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'news/post.html')

    def test_draft_not_accessible(self):
        """Draft is not accessible via published manager."""
        response = self.client.get(self.draft_news.get_absolute_url())
        self.assertEqual(response.status_code, 404)

    # --- Categories and tags ---

    def test_category_page(self):
        """Category page shows news from that category."""
        response = self.client.get(reverse('category', kwargs={'cat_slug': self.category.slug}))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Published')

    def test_tag_page(self):
        """Tag page works correctly."""
        tag = TagPost.objects.create(tag='Football', slug='futbol')
        self.published_news.tags.add(tag)
        response = self.client.get(reverse('tag', kwargs={'tag_slug': tag.slug}))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Published')

    # --- Create news (permissions) ---

    def test_add_page_redirects_anonymous(self):
        """Anonymous user cannot access the add page."""
        response = self.client.get(reverse('add_page'))
        self.assertNotEqual(response.status_code, 200)
        self.assertEqual(response.status_code,302)

    def test_add_page_forbidden_for_regular_user(self):
        """Regular user cannot add news (permission required)."""
        self.client.login(username='author', password='testpass')
        response = self.client.get(reverse('add_page'))
        self.assertEqual(response.status_code, 403)

    def test_add_page_allowed_for_staff(self):
        """Staff user can open the add page."""
        self.client.login(username='editor', password='testpass')
        response = self.client.get(reverse('add_page'))
        self.assertEqual(response.status_code, 200)

    def test_add_page_generates_slug(self):
        """Creating a news item through the form does not require a slug."""
        self.client.login(username='editor', password='testpass')

        response = self.client.post(reverse('add_page'), {
            'title': 'New post',
            'content': 'News content',
            'is_published': 'on',
            'category': self.category.pk,
        })

        news = News.objects.get(title='New post')
        self.assertRedirects(response, news.get_absolute_url())
        self.assertEqual(news.slug, 'new-post')

    # --- Edit news (permissions) ---

    def test_edit_page_forbidden_for_regular_user(self):
        """A user without change_news permission cannot edit news."""
        self.client.login(username='author', password='testpass')

        response = self.client.get(
            reverse('update_page', kwargs={'pk': self.published_news.pk})
        )

        self.assertEqual(response.status_code, 403)

    def test_edit_page_allowed_with_permission(self):
        """A user with change_news permission can edit a news item."""
        self.client.login(username='editor', password='testpass')

        response = self.client.post(
            reverse('update_page', kwargs={'pk': self.published_news.pk}),
            {
                'title': 'Edited news',
                'content': 'Updated content',
                'is_published': 'on',
                'category': self.category.pk,
            },
        )

        self.assertRedirects(response, reverse('home'))
        self.published_news.refresh_from_db()
        self.assertEqual(self.published_news.title, 'Edited news')

    # --- Comments ---

    def test_comment_form_shown_for_authenticated(self):
        """Comment form is shown to authenticated users."""
        self.client.login(username='author', password='testpass')
        response = self.client.get(self.published_news.get_absolute_url())
        self.assertContains(response, 'Написать комментарий')

    def test_comment_form_hidden_for_anonymous(self):
        """Comment form is hidden from anonymous users."""
        response = self.client.get(self.published_news.get_absolute_url())
        self.assertNotContains(response, 'Написать комментарий')

    def test_post_comment(self):
        """Authenticated user can post a comment."""
        self.client.login(username='author', password='testpass')
        response = self.client.post(
            self.published_news.get_absolute_url(),
            {'content_com': 'Great news!'},
        )
        self.assertRedirects(response, self.published_news.get_absolute_url())
        self.assertEqual(self.published_news.comments.count(), 1)
        self.assertEqual(self.published_news.comments.first().content_com, 'Great news!')
