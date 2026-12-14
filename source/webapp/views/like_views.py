from django.shortcuts import get_object_or_404
from django.contrib.auth.mixins import LoginRequiredMixin
from webapp.models import Like, Article, Comment
from django.views.generic import View
from django.http import JsonResponse


class LikeArticleView(LoginRequiredMixin, View):
    model = Like

    def post(self, request, pk):
        article = get_object_or_404(Article, pk=pk)
        like, _ = Like.objects.get_or_create(user=request.user)
        if like.article.filter(pk=article.pk).exists():
            like.article.remove(article)
        else:
            like.article.add(article)
        article_likes = Like.objects.filter(article=article)
        likes_count = article_likes.count()
        liked = article_likes.filter(user=request.user).exists()
        return JsonResponse({"likes_count": likes_count, 'liked': liked})


class LikeCommentView(LoginRequiredMixin, View):
    model = Like

    def post(self, request, pk):
        comment = get_object_or_404(Comment, pk=pk)
        like, _ = Like.objects.get_or_create(user=request.user)
        if like.comment.filter(pk=article.pk).exists():
            like.comment.remove(comment)
        else:
            like.comment.add(comment)
        comment_likes = Like.objects.filter(comment=comment)
        likes_count = comment_likes.count()
        liked = comment_likes.filter(user=request.user).exists()
        return JsonResponse({"likes_count": likes_count, 'liked': liked})




