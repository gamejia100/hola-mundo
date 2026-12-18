#!/usr/bin/env python3
"""Programa Hola Mundo.

Uso:
    python3 src/saludo.py                     # imprime ¡Hola, Mundo!
    python3 src/saludo.py --nombre Ana        # imprime ¡Hola, Ana!
    python3 src/saludo.py --nombre Ana --veces 3
    python3 src/saludo.py --mayusculas        # imprime ¡HOLA, MUNDO!
"""

import argparse
import sys

VERSION = "1.1.0"


def saludo(nombre: str = "Mundo", mayusculas: bool = False) -> str:
    """Devuelve el saludo para un nombre dado."""
    texto = f"¡Hola, {nombre}!"
    return texto.upper() if mayusculas else texto


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Imprime un saludo.")
    parser.add_argument(
        "--nombre",
        default="Mundo",
        help="Nombre a saludar (por defecto: Mundo).",
    )
    parser.add_argument(
        "--veces",
        type=int,
        default=1,
        help="Cuántas veces imprimir el saludo (por defecto: 1).",
    )
    parser.add_argument(
        "--mayusculas",
        action="store_true",
        help="Imprime el saludo en MAYÚSCULAS.",
    )
    parser.add_argument(
        "--version",
        action="version",
        version=f"%(prog)s {VERSION}",
    )
    args = parser.parse_args(argv)
    if args.veces < 1:
        parser.error("--veces debe ser un número entero mayor o igual a 1")
    for _ in range(args.veces):
        print(saludo(args.nombre, mayusculas=args.mayusculas))
    return 0


if __name__ == "__main__":
    sys.exit(main())
