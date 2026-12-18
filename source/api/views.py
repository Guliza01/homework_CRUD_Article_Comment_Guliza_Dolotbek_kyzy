from django.shortcuts import render
from django.views import View, APIView
from webapp.models import Article
from api.serializers import ArticleSerializer
from django.http import JsonResponse
from rest_framework.status import Response


class ArticleView(APIView):
    def get(self,request, *args, **kwargs):
        articles = Article.objects.all()
        serializer = ArticleSerializer(articles, many=True)
        return Response(serializer.data)

    def post(self, request, *args, **kwargs):
        serializer = ArticleSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, safe=False)
        else:
            return Response(serializer.errors, status=HTTPStatus.BAD_REQUEST)

