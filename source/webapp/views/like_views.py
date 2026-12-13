from django.shortcuts import get_object_or_404
from django.contrib.auth.mixins import LoginRequiredMixin
from webapp.models import Like, Article
from django.views.generic import View
from django.http import JsonResponse


class LikeArticleView(LoginRequiredMixin, View):
    model = Like
    context_object_name = "like_obj"

    def post(self, request, pk):
        article = get_object_or_404(Article, pk=pk)
        like, _ = Like.objects.get_or_create(user=request.user)
        if like.article.filter(pk=article.pk).exists():
            like.article.remove(article)
        else:
            like.article.add(article)
        likes_count = Like.objects.filter(article=article).count()
        liked = Like.objects.filter(article=article).exists()
        return JsonResponse({"like": likes_count, 'liked': liked})



