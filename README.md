# Hola Mundo

Un proyecto mínimo en Python para demostrar un flujo completo con GitHub:
código, pruebas, documentación, licencia y publicación automática con GitHub Actions.

## Uso

```bash
python3 src/saludo.py
# → ¡Hola, Mundo!

python3 src/saludo.py --nombre Ana
# → ¡Hola, Ana!

python3 src/saludo.py --nombre Ana --veces 3
# → ¡Hola, Ana!  (3 veces)

python3 src/saludo.py --mayusculas
# → ¡HOLA, MUNDO!

python3 src/saludo.py --version
# → saludo.py 1.1.0
```

## Pruebas

Las pruebas usan solo la biblioteca estándar (no requieren instalar nada):

```bash
python3 -m unittest discover -s tests -v
```

## Estructura

```
hola-mundo/
├── .github/workflows/ci.yml   # CI: ejecuta las pruebas en cada push
├── src/saludo.py              # Código principal
├── tests/test_saludo.py       # Pruebas unitarias
├── LICENSE                    # Licencia MIT
├── .gitignore                 # Archivos ignorados por Git
├── docs/                        # Documentación adicional
└── README.md                  # Este archivo
```

## Licencia

MIT — ver [LICENSE](LICENSE).
