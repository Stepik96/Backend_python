"""
Настройки ASGI для проекта blogicum.

Переменная application предоставляет серверу приложение Django.

Документация:
https://docs.djangoproject.com/en/5.1/howto/deployment/asgi/
"""

import os

from django.core.asgi import get_asgi_application

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "blogicum.settings")

application = get_asgi_application()
