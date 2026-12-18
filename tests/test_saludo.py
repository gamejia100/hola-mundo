"""Pruebas para src/saludo.py (sin dependencias externas)."""

import unittest
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from saludo import main, saludo  # noqa: E402


class TestSaludo(unittest.TestCase):
    def test_saludo_por_defecto(self):
        self.assertEqual(saludo(), "¡Hola, Mundo!")

    def test_saludo_personalizado(self):
        self.assertEqual(saludo("Ana"), "¡Hola, Ana!")

    def test_main_devuelve_cero(self):
        self.assertEqual(main([]), 0)


if __name__ == "__main__":
    unittest.main()
