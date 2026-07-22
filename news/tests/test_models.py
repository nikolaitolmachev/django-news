from django.test import TestCase
from django.contrib.auth import get_user_model

from news.models import News, Category, TagPost, Comment
from news.utils import translit_to_eng


User = get_user_model()


class NewsModelTest(TestCase):
    user: User
    category: Category
    tag: TagPost

    @classmethod
    def setUpTestData(cls):
        cls.user = User.objects.create_user(username='author', password='pass')
        cls.category = Category.objects.create(name='Politics', slug='politika')
        cls.tag = TagPost.objects.create(tag='Elections', slug='vybory')

    def test_create_news_with_slug(self):
        """News is created and slug is auto-generated."""
        news = News.objects.create(
            title='Test news',
            content='News content.',
            category=self.category,
            author=self.user,
            is_published=True,
        )
        self.assertEqual(news.slug, 'test-news')
        self.assertEqual(news.title, 'Test news')
        self.assertTrue(news.is_published)

    def test_transliteration_of_e(self):
        """The Russian letter 'э' is transliterated as 'e'."""
        self.assertEqual(translit_to_eng('Электроника'), 'elektronika')

    def test_slug_not_overwritten_on_update(self):
        """Slug is not regenerated when the title changes."""
        news = News.objects.create(
            title='Original',
            content='...',
            category=self.category,
            author=self.user,
        )
        original_slug = news.slug
        news.title = 'Updated title'
        news.save()
        self.assertEqual(news.slug, original_slug)

    def test_duplicate_titles_get_unique_slugs(self):
        """News with the same title receive incrementing slug suffixes."""
        first_news = News.objects.create(
            title='Same title', content='...', category=self.category,
            author=self.user,
        )
        second_news = News.objects.create(
            title='Same title', content='...', category=self.category,
            author=self.user,
        )

        self.assertEqual(first_news.slug, 'same-title')
        self.assertEqual(second_news.slug, 'same-title-2')

    def test_published_manager_filters(self):
        """PublishedManager returns only published news."""
        News.objects.create(
            title='Published',
            content='...',
            category=self.category,
            author=self.user,
            is_published=True
        )
        News.objects.create(title='Draft', content='...', category=self.category, author=self.user, is_published=False)
        self.assertEqual(News.published.count(), 1)

    def test_category_relationship(self):
        """Category relationship works via related_name='posts'."""
        News.objects.create(title='A', content='...', category=self.category, author=self.user, is_published=True)
        News.objects.create(title='B', content='...', category=self.category, author=self.user, is_published=True)
        self.assertEqual(self.category.posts.count(), 2)

    def test_tags_relationship(self):
        """Tags are assigned via M2M."""
        news = News.objects.create(title='With tags', content='...', category=self.category, author=self.user)
        news.tags.add(self.tag)
        self.assertIn(self.tag, news.tags.all())

    def test_comment_fk_relationship(self):
        """Comment is linked to news via ForeignKey."""
        news = News.objects.create(
            title='With comment',
            content='...',
            category=self.category,
            author=self.user,
            is_published=True
        )
        comment = Comment.objects.create(news=news, content_com='Great news!', author=self.user)
        self.assertEqual(news.comments.count(), 1)
        self.assertEqual(comment.news, news)

    def test_get_absolute_url(self):
        """get_absolute_url returns the correct path."""
        news = News.objects.create(title='URL test', content='...', category=self.category, author=self.user)
        self.assertEqual(news.get_absolute_url(), f'/post/{news.slug}/')

    def test_str_representation(self):
        """__str__ returns title and first part of content."""
        news = News.objects.create(
            title='Heading',
            content='First 20 chars of text',
            category=self.category,
            author=self.user
        )
        self.assertIn('Heading', str(news))
        self.assertIn('First 20 chars', str(news))
