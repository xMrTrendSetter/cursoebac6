"""Verifica as respostas públicas sem precisar iniciar um servidor HTTP."""

import unittest
from unittest.mock import patch

from fastapi.testclient import TestClient

from main import app


class ApiTests(unittest.TestCase):
    def setUp(self):
        self.client = TestClient(app)

    def tearDown(self):
        self.client.close()

    def test_index(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["docs"], "/docs")

    def test_health_uses_environment(self):
        with patch.dict("os.environ", {"APP_ENV": "test"}):
            response = self.client.get("/health")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"status": "ok", "environment": "test"})

    def test_list_pokemons(self):
        response = self.client.get("/pokemons")
        self.assertEqual(response.status_code, 200)
        self.assertEqual([item["id"] for item in response.json()], [1, 4, 7])

    def test_get_pokemon(self):
        response = self.client.get("/pokemons/4")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"id": 4, "name": "Charmander", "types": ["fire"]})

    def test_missing_pokemon(self):
        response = self.client.get("/pokemons/999")
        self.assertEqual(response.status_code, 404)

    def test_invalid_id(self):
        self.assertEqual(self.client.get("/pokemons/invalid").status_code, 422)


if __name__ == "__main__":
    unittest.main()
