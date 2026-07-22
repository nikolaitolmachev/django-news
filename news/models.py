from django.db import models
from django.urls import reverse
from django.core.validators import MaxLengthValidator
from django.contrib.auth import get_user_model
from django.utils.text import slugify

from .utils import translit_to_eng


class PublishedManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(is_published=True)


class News(models.Model):
    title = models.CharField(max_length=255, verbose_name='Заголовок')
    slug = models.SlugField(
        max_length=255,
        unique=True,
        db_index=True,
        verbose_name='Slug',
        validators=[
            MaxLengthValidator(255, message='Максимум 255 символов'),
        ],
    )

    photo = models.ImageField(upload_to='photos/%Y/%m/%d/', default=None, blank=True, null=True, verbose_name='Фото')

    content = models.TextField(blank=True, verbose_name='Текст новости')
    time_created = models.DateTimeField(auto_now_add=True, verbose_name='Время создания')
    time_updated = models.DateTimeField(auto_now=True, verbose_name='Время изменения')
    is_published = models.BooleanField(default=False, verbose_name='Статус')
    category = models.ForeignKey('Category', on_delete=models.PROTECT, related_name='posts', verbose_name='Категория')
    tags = models.ManyToManyField('TagPost', blank=True, related_name='tags', verbose_name='Теги')
    author = models.ForeignKey(
        get_user_model(),
        on_delete=models.SET_NULL,
        related_name='posts',
        null=True,
        default=None
    )

    objects = models.Manager()
    published = PublishedManager()

    def __str__(self):
        return f'{self.title}: {self.content[0:21]}'

    class Meta:
        verbose_name = 'Новости'
        verbose_name_plural = 'Новости'
        ordering = ['-time_created']
        indexes = [
            models.Index(fields=['-time_created'])
        ]

    def get_absolute_url(self):
        return reverse('post', kwargs={'post_slug': self.slug})

    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(translit_to_eng(self.title)) or 'news'
            max_length = self._meta.get_field('slug').max_length
            slug = base_slug[:max_length]
            suffix_number = 2

            while News.objects.filter(slug=slug).exclude(pk=self.pk).exists():
                suffix = f'-{suffix_number}'
                slug = f'{base_slug[:max_length - len(suffix)]}{suffix}'
                suffix_number += 1

            self.slug = slug
        super().save(*args, **kwargs)


class Category(models.Model):
    name = models.CharField(max_length=100, db_index=True, verbose_name='Категория')
    slug = models.SlugField(max_length=255, unique=True, db_index=True, verbose_name='Slug')

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse('category', kwargs={'cat_slug': self.slug})

    class Meta:
        ordering = ['name']
        verbose_name = 'Категории'
        verbose_name_plural = 'Категории'


class TagPost(models.Model):
    tag = models.CharField(max_length=100, db_index=True)
    slug = models.SlugField(max_length=255, unique=True, db_index=True)

    def __str__(self):
        return self.tag

    def get_absolute_url(self):
        return reverse('tag', kwargs={'tag_slug': self.slug})

    class Meta:
        ordering = ['tag']
        verbose_name = 'Тег'
        verbose_name_plural = 'Теги'


class Comment(models.Model):
    news = models.ForeignKey('News', on_delete=models.CASCADE, related_name='comments', verbose_name='Новость')
    content_com = models.TextField(blank=False, null=False, verbose_name='Комментарий')
    time_created = models.DateTimeField(auto_now_add=True, verbose_name='Время написания')
    author = models.ForeignKey(
        get_user_model(),
        on_delete=models.SET_NULL,
        related_name='comments',
        null=True,
        blank=False
    )

    def __str__(self):
        return self.content_com

    class Meta:
        ordering = ['-time_created']
        verbose_name = 'Комментарий'
        verbose_name_plural = 'Комментарии'
