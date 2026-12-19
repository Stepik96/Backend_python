"""Справочник PokéAPI и консольный менеджер команды."""
import json
import re
import sys
from urllib.error import HTTPError
from urllib.request import Request, urlopen

API = "https://pokeapi.co/api/v2/pokemon/"


def request(url):
    try:
        with urlopen(Request(url, headers={"User-Agent": "BackendPython/1.0", "Accept": "application/json"}), timeout=8) as response:
            return json.load(response)
    except HTTPError as exc:
        if exc.code == 404:
            raise ValueError("Покемон не найден.") from exc
        raise ValueError(f"Ошибка API {exc.code}") from exc
    except (OSError, ValueError) as exc:
        raise ValueError("Не удалось получить данные API.") from exc


def lookup(name):
    name = name.strip().lower()
    if not re.fullmatch(r"[a-z0-9-]+", name):
        raise ValueError("Введите имя латиницей.")
    return request(API + name + "/")


def describe(p):
    types = ", ".join(t["type"]["name"] for t in p["types"])
    abilities = ", ".join(a["ability"]["name"] for a in p["abilities"])
    return (f"Имя: {p['name']} | Тип: {types} | Вес: {p['weight']/10:g} кг | "
            f"Рост: {p['height']/10:g} м | Способности: {abilities}")


def battle(first, second):
    if first["name"] == second["name"]:
        raise ValueError("Нужны два разных участника.")
    def strength(p):
        return sum(s["base_stat"] for s in p["stats"])

    a, b = strength(first), strength(second)
    winner = first if a > b else second
    result = "Ничья" if a == b else "Победитель: " + winner["name"]
    return f"{first['name']} {a} : {b} {second['name']}. {result}"


def command(team, line):
    match line.lower().split():
        case ["+", name]:
            p = lookup(name)
            if p["name"] in team:
                return "Уже в команде."
            team[p["name"]] = p
            return describe(p)
        case ["-", name]:
            team.pop(name)
            return "Удалён: " + name
        case ["?", name]:
            return describe(team[name])
        case ["список"]:
            return "\n".join(map(describe, team.values())) or "Команда пуста."
        case ["бой", a, b]:
            return battle(team[a], team[b])
        case _:
            return "Неизвестная команда."


def manager():
    team = {}
    print("+ имя | - имя | ? имя | список | бой имя1 имя2 | выход")
    while (line := input("> ").strip().lower()) != "выход":
        try:
            print(command(team, line))
        except KeyError as exc:
            print("Нет в команде:", exc.args[0])
        except ValueError as exc:
            print(exc)


if __name__ == "__main__":
    try:
        if sys.argv[1:] == ["team"]:
            manager()
        else:
            for i, p in enumerate(request(API + "?limit=20")["results"], 1):
                print(i, p["name"])
            print(describe(lookup(input("Имя покемона: "))))
    except ValueError as exc:
        sys.exit(str(exc))
    except (EOFError, KeyboardInterrupt):
        print()

