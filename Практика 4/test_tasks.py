import unittest
from unittest.mock import patch

from django.test import Client

import dogs
import pokemon


def sample(name):
    return dict(name=name, weight=75, height=6, types=[{"type": {"name": "fairy"}}],
                abilities=[{"ability": {"name": "cute-charm"}}],
                stats=[{"base_stat": len(name)}])


class Exercises(unittest.TestCase):
    def test_details(self):
        text = pokemon.describe(sample("clefairy"))
        for part in ("7.5 кг", "0.6 м", "fairy", "cute-charm"):
            self.assertIn(part, text)

    @patch("pokemon.lookup", side_effect=sample)
    def test_team(self, lookup):
        team = {}
        for line in ("+ Ditto", "+ ditto", "+ clefairy"):
            pokemon.command(team, line)
        self.assertEqual(len(team), 2)
        self.assertIn("ditto", pokemon.command(team, "? Ditto"))
        self.assertIn("Победитель: clefairy", pokemon.command(team, "бой ditto clefairy"))
        pokemon.command(team, "- ditto")
        self.assertNotIn("ditto", pokemon.command(team, "список"))

    def test_self_battle(self):
        with self.assertRaises(ValueError):
            pokemon.battle(sample("ditto"), sample("ditto"))

    @patch.object(dogs, "fetch", side_effect=[{"chow": [], "dingo": []},
                                             "https://example.org/a.jpg", OSError()])
    def test_gallery(self, fetch):
        page = Client().get("/", {"breeds": "Chow, chow, unknown, dingo"})
        html = page.content.decode()
        self.assertEqual(html.count("<img"), 1)
        self.assertEqual(html.count("<li "), 2)
        self.assertIn("Неизвестная порода: unknown", html)
        self.assertIn("Фото недоступно: dingo", html)
