"""Pruebas para src/saludo.py (sin dependencias externas)."""

import contextlib
import io
import unittest
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from saludo import VERSION, main, saludo  # noqa: E402


def capturar_salida(argv):
    buffer = io.StringIO()
    with contextlib.redirect_stdout(buffer):
        codigo = main(argv)
    return codigo, buffer.getvalue()


class TestSaludo(unittest.TestCase):
    def test_saludo_por_defecto(self):
        self.assertEqual(saludo(), "¡Hola, Mundo!")

    def test_saludo_personalizado(self):
        self.assertEqual(saludo("Ana"), "¡Hola, Ana!")

    def test_saludo_en_mayusculas(self):
        self.assertEqual(saludo("Ana", mayusculas=True), "¡HOLA, ANA!")

    def test_main_devuelve_cero(self):
        self.assertEqual(main([]), 0)

    def test_main_imprime_una_vez_por_defecto(self):
        codigo, salida = capturar_salida([])
        self.assertEqual(codigo, 0)
        self.assertEqual(salida, "¡Hola, Mundo!\n")

    def test_main_repite_el_saludo(self):
        codigo, salida = capturar_salida(["--nombre", "Ana", "--veces", "3"])
        self.assertEqual(codigo, 0)
        self.assertEqual(salida, "¡Hola, Ana!\n" * 3)

    def test_main_mayusculas(self):
        codigo, salida = capturar_salida(["--mayusculas"])
        self.assertEqual(codigo, 0)
        self.assertEqual(salida, "¡HOLA, MUNDO!\n")

    def test_version_definida(self):
        self.assertEqual(VERSION, "1.1.0")


if __name__ == "__main__":
    unittest.main()
