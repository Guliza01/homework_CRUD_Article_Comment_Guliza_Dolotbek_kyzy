from django.db import models
from django.contrib.auth import get_user_model

class Like(models.Model):
    user = models.ForeignKey(get_user_model, related_name='likes', on_delete=models.CASCADE, verbose_name='User')
    article = models.ManyToManyField('webapp.Article', blank=True, related_name='article_likes', on_delete=models.CASCADE, verbose_name='Статья')
    comment = models.ManyToManyField('webapp.Comment', blank=True, related_name='comment_likes', on_delete=models.CASCADE, verbose_name='Комментарий')

    def __str__(self):
        return (f'User: {self.user.username}'
                f'Article: {self.article.title}'
                f'Comment: {self.comment.title}')

    @property
    def article_like_count(self):
        return self.article_likes.count()

    @property
    def comment_like_count(self):
        return self.comment_likes.count()
