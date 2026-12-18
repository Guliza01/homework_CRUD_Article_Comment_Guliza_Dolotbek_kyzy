from django.urls import path
from webapp.views import IndexView, ArticleCreateView, ArticleView, ArticleUpdateView, ArticleDeleteView, \
    CommentCreateView, CommentUpdateView, CommentDeleteView, \
    LikeArticleView, LikeCommentView, \
    get_token_view

app_name = 'webapp'

urlpatterns = [
    path('', IndexView.as_view(), name='article_list'),
    path('article/add/', ArticleCreateView.as_view(), name='article_create'),
    path('article/<int:pk>/', ArticleView.as_view(), name='article_view'),
    path('article/<int:pk>/update/', ArticleUpdateView.as_view(), name='article_update'),
    path('article/<int:pk>/delete/', ArticleDeleteView.as_view(), name='article_delete'),
    path('article/<int:pk>/comment/add/', CommentCreateView.as_view(), name='comment_create'),
    path("comment/<int:pk>/update/", CommentUpdateView.as_view(), name="comment_update"),
    path("comment/<int:pk>/delete/", CommentDeleteView.as_view(), name="comment_delete"),
    path('article/<int:pk>/like/', LikeArticleView.as_view(), name='like_article'),
    path('comment/<int:pk>/like/', LikeCommentView.as_view(), name='like_comment'),
    path('get-token/', get_token_view, name='get_token'),
]
