#!/usr/bin/env python3
"""Programa Hola Mundo.

Uso:
    python3 src/saludo.py            # imprime Hola, Mundo!
    python3 src/saludo.py --nombre Ana
"""

import argparse
import sys


def saludo(nombre: str = "Mundo") -> str:
    """Devuelve el saludo para un nombre dado."""
    return f"¡Hola, {nombre}!"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Imprime un saludo.")
    parser.add_argument(
        "--nombre",
        default="Mundo",
        help="Nombre a saludar (por defecto: Mundo).",
    )
    args = parser.parse_args(argv)
    print(saludo(args.nombre))
    return 0


if __name__ == "__main__":
    sys.exit(main())
