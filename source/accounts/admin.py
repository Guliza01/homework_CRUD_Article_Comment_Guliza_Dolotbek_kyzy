from django.contrib import admin
from django.contrib.auth import get_user_model
from django.contrib.auth.admin import UserAdmin
from .models import Profile


class ProfileInLine(admin.StackedInline):
    model = Profile
    fields = ['birthday', 'avatar'] #поля которые хотим добавить в админ страницу


class ProfileUser(UserAdmin):
    inlines = [ProfileInLine]  #добавляем в линию

User = get_user_model()
admin.site.unregister(User)
admin.site.register(User, ProfileUser) #В конце нужно перерегистрировать модель пользователя, чтобы для неё применялся новый админ-класс ProfileAdmin вместо стандартного UserAdmin
#
# Класс ProfileInline наследуется от StackedInline - одного из типов встраиваемых админ-классов - т.е. тех,
# которые выводят объекты своей модели на страницах других моделей по наличию внешних ключей или полей 1-к-1.
# При этом они не выводят сам внешний ключ, т.к. связь устанавливается автоматически.
#
# Встраиваемые админ-классы не работают с полями ManyToMany т.к. внешние ключи в них находятся в промежуточной таблице.
# Встраиваемый админ-класс в этом случае можно применить только к промежуточной таблице, или вывести красивые виджеты для поля ManyToMany с помощью настроек filter_horizontal и filter_vertical в админ-классе главной модели.
# StackedInline выводит свои поля в столбик, по одному на строке, и подходит для связей типа "один-к-одному" и при большом количестве полей в связанной модели. Другой класс - TabularInline - выводит свои поля в виде таблицы, и подходит для связей "один-ко-многим" и при небольшом количестве полей в связанной модели.
# Второй класс - ProfileAdmin добавляет в стандартный админ-класс UserAdmin свойство inlines, где мы указываем наш встраиваемый админ-класс ProfileInline.