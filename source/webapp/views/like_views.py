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
        like.article.add(article)
        return JsonResponse({"likes_count": Like.objects.filter(article=article).count(),
                             'liked': True})

    def delete(self, request, pk):
        article = get_object_or_404(Article, pk=pk)
        like = Like.objects.filter(user=request.user).first()
        if like is not None:
            like.article.remove(article)
        return JsonResponse({
            "likes_count": Like.objects.filter(article=article).count(),
            "liked": False,
        })


class LikeCommentView(LoginRequiredMixin, View):
    model = Like

    def post(self, request, pk):
        comment = get_object_or_404(Comment, pk=pk)
        like, _ = Like.objects.get_or_create(user=request.user)
        like.comment.add(comment)
        likes_count = Like.objects.filter(comment=comment).count()
        return JsonResponse({"likes_count": likes_count, 'liked': True})

    def delete(self, request, pk):
        comment = get_object_or_404(Comment, pk=pk)
        like = Like.objects.filter(user=request.user).first()
        if like is not None:
            like.comment.remove(comment)
        return JsonResponse({
            "likes_count": Like.objects.filter(comment=comment).count(),
            "liked": False,
        })





