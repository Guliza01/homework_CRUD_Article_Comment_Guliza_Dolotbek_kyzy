from django.db import models
from django.contrib.auth import get_user_model


class Profile(models.Model):
    user = models.OneToOneField(get_user_model(), on_delete=models.CASCADE, verbose_name="Пользователь")
    avatar = models.ImageField(null=True, blank=True, upload_to="uploads", verbose_name='Аватар')
    birthday = models.DateField(null=True, blank=True, verbose_name='Дата рождения')

    class Meta:
        verbose_name = "Профиль пользователя"
        verbose_name_plural = "Профили пользователей"
