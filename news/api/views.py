from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.pagination import PageNumberPagination

from .serializers import NewsSerializer
from news.models import News
from .permissions import IsAdminOrReadOnly


class NewsAPISetPagination(PageNumberPagination):
    page_size = 10
    page_size_query_param = 'page_size'
    max_page_size = 100


class NewsViewSet(viewsets.ModelViewSet):
    queryset = News.objects.all().select_related('category', 'author').prefetch_related('tags', 'comments')
    serializer_class = NewsSerializer
    permission_classes = (IsAdminOrReadOnly,)
    pagination_class = NewsAPISetPagination
    filterset_fields = ('category', 'is_published', 'author')
    search_fields = ('title', 'content')
    ordering_fields = ('time_created', 'time_updated', 'title')
    ordering = ('-time_created',)

    @action(methods=['get'], detail=True)
    def category(self, request, pk=None):
        _ = pk  # required by DRF @action(detail=True), lookup done via get_object()
        news = self.get_object()
        category = news.category
        return Response({'id': category.pk, 'name': category.name, 'slug': category.slug})
