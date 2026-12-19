"""Локальное Django-приложение с галереей Dog CEO."""
import json
import sys
from pathlib import Path
from urllib.request import urlopen

import django
from django.conf import settings
from django.core.management import execute_from_command_line
from django.shortcuts import render
from django.urls import path

settings.configure(
    DEBUG=True, SECRET_KEY="local-demo-only", ROOT_URLCONF=__name__,
    ALLOWED_HOSTS=["localhost", "127.0.0.1", "testserver"],
    TEMPLATES=[{"BACKEND": "django.template.backends.django.DjangoTemplates",
                "DIRS": [Path(__file__).parent]}],
)
django.setup()


def fetch(endpoint):
    with urlopen("https://dog.ceo/api/" + endpoint, timeout=5) as response:
        data = json.load(response)
    if data["status"] != "success":
        raise ValueError("Dog CEO")
    return data["message"]


def breeds():
    return list(enumerate(sorted(fetch("breeds/list/all")), 1))


def photo(name):
    return fetch(f"breed/{name}/images/random")


def gallery(request):
    query = request.GET.get("breeds", "")
    errors, images, options = [], [], []
    try:
        options = breeds()
    except (OSError, ValueError, KeyError):
        errors.append("Список пород временно недоступен.")
    names = dict.fromkeys(part.strip() for part in query.lower().split(","))
    allowed = {name for _, name in options}
    for name in names:
        if not name or not options:
            continue
        if name not in allowed:
            errors.append("Неизвестная порода: " + name)
            continue
        try:
            images.append((name, photo(name)))
        except (OSError, ValueError, KeyError):
            errors.append("Фото недоступно: " + name)
    return render(request, "dogs.html", {
        "query": query, "options": options, "errors": errors, "images": images,
    })


urlpatterns = [path("", gallery)]

if __name__ == "__main__":
    execute_from_command_line(sys.argv)
