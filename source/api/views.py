from webapp.models import Article, Comment
from api.serializers import ArticleSerializer, CommentSerializer
from rest_framework.response import Response
from rest_framework.views import APIView
from django.shortcuts import get_object_or_404
from http import HTTPStatus


class ArticleView(APIView):
    def get(self, request, *args, **kwargs):
        articles = Article.objects.all()
        serializer = ArticleSerializer(articles, many=True)
        return Response(serializer.data, status=HTTPStatus.OK)

    def post(self, request, *args, **kwargs):
        serializer = ArticleSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(author_id=1)
            return Response(serializer.data, status=HTTPStatus.CREATED)
        else:
            return Response(serializer.errors, status=HTTPStatus.BAD_REQUEST)


class ArticleDetailView(APIView):
    def get(self, request, pk):
        article = get_object_or_404(Article, pk=pk)
        serializer = ArticleSerializer(article)
        return Response(serializer.data, status=HTTPStatus.OK)

    def put(self, request, pk):
        article = get_object_or_404(Article, pk=pk)
        serializer = ArticleSerializer(article, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=HTTPStatus.OK)
        else:
            return Response(serializer.errors, status=HTTPStatus.BAD_REQUEST)

    def delete(self, request, pk):
        article = get_object_or_404(Article, pk=pk)
        article.delete()
        return Response(status=HTTPStatus.NO_CONTENT)


class CommentView(APIView):
    def get(self, request, pk):
        comments = Comment.objects.filter(article_id=pk)
        serializer = CommentSerializer(comments, many=True)
        return Response(serializer.data, status=HTTPStatus.OK)

    def post(self, request, pk):
        serializer = CommentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(author_id=1, article_id=pk)
            return Response(serializer.data, status=HTTPStatus.CREATED)
        else:
            return Response(serializer.errors, status=HTTPStatus.BAD_REQUEST)


class CommentDetailView(APIView):
    def get(self, request, pk, comment_pk):
        comment = Comment.objects.filter(id=comment_pk, article_id=pk).first()
        serializer = CommentSerializer(comment)
        return Response(serializer.data, status=HTTPStatus.OK)

    def put(self, request, pk, comment_pk):
        comment = Comment.objects.filter(id=comment_pk, article_id=pk).first()
        serializer = CommentSerializer(comment, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=HTTPStatus.OK)
        else:
            return Response(serializer.errors, status=HTTPStatus.BAD_REQUEST)

    def delete(self, request, pk, comment_pk):
        comment = Comment.objects.filter(id=comment_pk, article_id=pk).first()
        comment.delete()
        return Response(status=HTTPStatus.NO_CONTENT)
