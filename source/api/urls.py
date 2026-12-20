from django.urls import path
from api.views import ArticleView, ArticleDetailView

urlpatterns = [
    path('articles/', ArticleView.as_view(), name='article-list'),
    path('articles/<int:pk>/', ArticleDetailView.as_view(), name='article-detail'),
]
