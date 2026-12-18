from datetime import date
from unittest.mock import patch

from django.test import RequestFactory, SimpleTestCase

from .views import calcular_cumpleanios


@patch("cumpleanios.views.timezone.localdate", return_value=date(2026, 12, 17))
class BirthdayViewTests(SimpleTestCase):
    def submit(self, birth_date, name="  Ana  "):
        request = RequestFactory().post("/", {"nombre": name, "fecha_nacimiento": birth_date})
        with patch("cumpleanios.views.render") as render:
            calcular_cumpleanios(request)
        return render.call_args.args[2]

    def test_birthday_includes_zero(self, _):
        data = self.submit("2023-12-17")
        self.assertEqual(data["nombre"], "Ana")
        self.assertEqual(data["edad"], 3)
        self.assertTrue(data["es_cumpleanios"])
        self.assertEqual(data["cuenta_regresiva"], [3, 2, 1, 0])

    def test_age_before_and_after_birthday(self, _):
        for birth, age in [("2000-12-18", 25), ("2000-12-16", 26)]:
            with self.subTest(birth=birth):
                data = self.submit(birth)
                self.assertEqual(data["edad"], age)
                self.assertFalse(data["es_cumpleanios"])
                self.assertEqual(data["cuenta_regresiva"], [])

    def test_future_birth_date(self, _):
        data = self.submit("2026-12-18")
        self.assertEqual(data["error"], "La fecha de nacimiento no puede ser mayor a la fecha actual.")
        self.assertNotIn("procesado", data)

    def test_invalid_or_incomplete_input(self, _):
        for birth, name in [("2025-02-29", "Ana"), ("", "Ana"), ("2000-01-01", " ")]:
            with self.subTest(birth=birth):
                data = self.submit(birth, name)
                self.assertIn("error", data)
                self.assertNotIn("procesado", data)
