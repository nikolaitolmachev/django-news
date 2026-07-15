from django.shortcuts import render, get_object_or_404, redirect
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin

from .models import News, TagPost
from .forms import AddPostForm, AddCommentForm
from .utils import DataMixin


class NewsHome(DataMixin, ListView):
    template_name = 'news/index.html'  # noinspection PyUnresolvedReferences
    context_object_name = 'posts'
    title_page = 'Главная страница'
    category_selected = 0

    def get_queryset(self):
        return News.published.all().select_related('category', 'author')


def about(request):
    return render(request, 'news/about.html', {'title': 'О сайте'})


class NewsDetailView(DataMixin, DetailView):
    template_name = 'news/post.html'
    slug_url_kwarg = 'post_slug'
    context_object_name = 'post'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        if 'form' not in kwargs:
            context['form'] = AddCommentForm()
        return self.get_mixin_context(context, title=context['post'].title)

    def get_object(self, queryset=None):
        return get_object_or_404(
            News.published.prefetch_related('comments__author', 'tags'),
            slug=self.kwargs[self.slug_url_kwarg],
        )

    def post(self, request, *args, **kwargs):
        # noinspection PyAttributeOutsideInit
        self.object = self.get_object()

        if not request.user.is_authenticated:
            return redirect(self.object.get_absolute_url())

        form = AddCommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.news = self.object
            comment.author = request.user
            comment.save()
            return redirect(self.object.get_absolute_url())

        return self.render_to_response(self.get_context_data(form=form))


class AddPage(PermissionRequiredMixin, LoginRequiredMixin, DataMixin, CreateView):
    form_class = AddPostForm
    template_name = 'news/addpage.html'
    title_page = 'Добавление новости'
    permission_required = 'news.add_news'

    def form_valid(self, form):
        n = form.save(commit=False)
        # noinspection PyUnresolvedReferences
        n.author = self.request.user
        return super().form_valid(form)


class UpdatePage(PermissionRequiredMixin, DataMixin, UpdateView):
    model = News
    fields = ['title', 'content', 'photo', 'is_published', 'category']
    template_name = 'news/addpage.html'
    success_url = reverse_lazy('home')
    title_page = 'Редактирование новости'
    permission_required = 'news.change_news'


class NewsCategory(DataMixin, ListView):
    template_name = 'news/index.html'
    context_object_name = 'posts'
    allow_empty = False

    def get_queryset(self):
        return News.published.filter(category__slug=self.kwargs['cat_slug']).select_related('category', 'author')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        cat = context['posts'][0].category

        return self.get_mixin_context(
            context,
            title='Категория - ' + cat.name,
            category_selected=cat.pk
        )


class NewsTags(DataMixin, ListView):
    template_name = 'news/index.html'
    context_object_name = 'posts'
    allow_empty = False

    def get_queryset(self):
        return News.published.filter(tags__slug=self.kwargs['tag_slug']).select_related('category', 'author')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        tag = TagPost.objects.get(slug=self.kwargs['tag_slug'])

        return self.get_mixin_context(
            context,
            title='Тег - ' + tag.tag,
            category_selected=None
        )
