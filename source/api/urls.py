from django.urls import path
from api.views import ArticleView, ArticleDetailView, CommentView, CommentDetailView

urlpatterns = [
    path('articles/', ArticleView.as_view(), name='article-list'),
    path('articles/<int:pk>/', ArticleDetailView.as_view(), name='article-detail'),
    path('articles/<int:pk>/comments/', CommentView.as_view(), name='comment-list'),
    path('articles/<int:pk>/comments/<int:comment_pk>/', CommentDetailView.as_view(), name='comment-detail'),
]
