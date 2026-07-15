from rest_framework import serializers
from news.models import News


class NewsSerializer(serializers.ModelSerializer):
    author = serializers.StringRelatedField(read_only=True)
    category_name = serializers.CharField(source='category.name', read_only=True)
    tag_list = serializers.StringRelatedField(source='tags', many=True, read_only=True)
    comments_count = serializers.IntegerField(source='comments.count', read_only=True)
    photo = serializers.ImageField(read_only=True)

    class Meta:
        model = News
        fields = (
            'id', 'title', 'slug', 'content', 'photo',
            'category', 'category_name', 'tags', 'tag_list', 'author',
            'comments_count',
            'time_created', 'time_updated', 'is_published',
        )
        read_only_fields = ('author', 'slug')
