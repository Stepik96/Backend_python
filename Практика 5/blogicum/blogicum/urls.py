"""
Общие маршруты проекта blogicum.

Список urlpatterns связывает адреса с обработчиками запросов.
Функция include подключает маршруты отдельных приложений.

Документация:
https://docs.djangoproject.com/en/5.1/topics/http/urls/
"""

from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("blog.urls", namespace="blog")),
    path("pages/", include("pages.urls", namespace="pages")),
]
