from rest_framework import serializers
from webapp.models import Article, Comment


class ArticleSerializer(serializers.ModelSerializer):
    class Meta:
        model = Article
        fields = ('id', 'title', 'author_id', 'status', 'content','created_at', 'updated_at')
        read_only_fields = ('status',)


class CommentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Comment
        fields = ('id', 'article_id', 'author_id', 'text', 'created_at', 'updated_at')

