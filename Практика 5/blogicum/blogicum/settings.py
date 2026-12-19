"""
Настройки проекта blogicum.

Создано командой django-admin startproject в Django 5.1.1.
Добавлены настройки приложений, шаблонов, статики и языка.

Описание настроек:
https://docs.djangoproject.com/en/5.1/topics/settings/
Полный список параметров:
https://docs.djangoproject.com/en/5.1/ref/settings/
"""

from pathlib import Path

# Пути внутри проекта строятся так: BASE_DIR / 'имя_папки'.
BASE_DIR = Path(__file__).resolve().parent.parent


# Настройки для локальной разработки.
# Подробнее: https://docs.djangoproject.com/en/5.1/howto/deployment/checklist/

# На рабочем сервере секретный ключ должен храниться в тайне.
SECRET_KEY = "django-insecure-5)!2sci&6$_^+(2g^u)azap=_nzbs2wdscw-ix-oz+a@=g!)n_"

# На рабочем сервере необходимо отключить режим отладки.
DEBUG = True

ALLOWED_HOSTS = []


# Подключённые приложения и обработчики запросов.

INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "blog.apps.BlogConfig",
    "pages.apps.PagesConfig",
]

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

ROOT_URLCONF = "blogicum.urls"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [BASE_DIR / "templates"],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.debug",
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]

WSGI_APPLICATION = "blogicum.wsgi.application"


# Настройки базы данных.
# https://docs.djangoproject.com/en/5.1/ref/settings/#databases

DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": BASE_DIR / "db.sqlite3",
    }
}


# Проверки надёжности паролей.
# https://docs.djangoproject.com/en/5.1/ref/settings/#auth-password-validators

AUTH_PASSWORD_VALIDATORS = [
    {
        "NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.MinimumLengthValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.CommonPasswordValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.NumericPasswordValidator",
    },
]


# Язык, часовой пояс и локализация.
# https://docs.djangoproject.com/en/5.1/topics/i18n/

LANGUAGE_CODE = "ru-ru"

TIME_ZONE = "UTC"

USE_I18N = True

USE_TZ = True


# Статические файлы: стили, скрипты и изображения.
# https://docs.djangoproject.com/en/5.1/howto/static-files/

STATIC_URL = "static/"
STATICFILES_DIRS = [BASE_DIR / "static"]

# Тип первичного ключа моделей по умолчанию.
# https://docs.djangoproject.com/en/5.1/ref/settings/#default-auto-field

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"
