from datetime import date
from unittest.mock import patch

from django.test import Client, SimpleTestCase
from django.urls import reverse


@patch("cumpleanios.views.timezone.localdate", return_value=date(2026, 12, 17))
class BirthdayTests(SimpleTestCase):
    def submit(self, birth_date, name="  Ana  "):
        return self.client.post(reverse("calcular_cumpleanios"), {
            "nombre": name, "fecha_nacimiento": birth_date,
        })

    def test_form_and_csrf(self, _):
        client = Client(enforce_csrf_checks=True)
        response = client.get("/")
        self.assertContains(response, 'name="csrfmiddlewaretoken"')
        self.assertContains(response, 'name="nombre"')
        self.assertContains(response, 'name="fecha_nacimiento"')
        self.assertNotContains(response, 'id="resultado"')
        self.assertEqual(client.post("/").status_code, 403)

    def test_birthday_includes_zero(self, _):
        response = self.submit("2023-12-17")
        self.assertEqual(response.context["nombre"], "Ana")
        self.assertEqual(response.context["edad"], 3)
        self.assertTrue(response.context["es_cumpleanios"])
        self.assertEqual(response.context["cuenta_regresiva"], [3, 2, 1, 0])
        self.assertContains(response, "<li>3</li><li>2</li><li>1</li><li>0</li>", html=True)
        self.assertContains(response, "¡Feliz cumpleaños!")
        self.assertNotContains(response, "Buena suerte")

    def test_age_before_and_after_birthday(self, _):
        for birth, age in [("2000-12-18", 25), ("2000-12-16", 26)]:
            with self.subTest(birth=birth):
                response = self.submit(birth)
                self.assertEqual(response.context["edad"], age)
                self.assertFalse(response.context["es_cumpleanios"])
                self.assertEqual(response.context["cuenta_regresiva"], [])
                self.assertContains(response, "Buena suerte para la próxima.")
                self.assertNotContains(response, "Cuenta regresiva:")
                self.assertNotContains(response, "¡Feliz cumpleaños!")
                self.assertNotContains(response, "Tienes ")

    def test_future_birth_date(self, _):
        response = self.submit("2026-12-18")
        self.assertContains(response, "La fecha de nacimiento no puede ser mayor a la fecha actual.")
        self.assertNotContains(response, 'id="resultado"')

    def test_invalid_or_incomplete_input(self, _):
        for birth, name in [("2025-02-29", "Ana"), ("", "Ana"), ("2000-01-01", " ")]:
            with self.subTest(birth=birth):
                response = self.submit(birth, name)
                self.assertContains(response, 'role="alert"')
                self.assertNotContains(response, 'id="resultado"')
