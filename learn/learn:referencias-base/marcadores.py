# /// script
# requires-python = ">=3.10"
# dependencies = ["pypdf>=5", "cryptography>=3.1"]
# ///
"""Imprime el árbol de marcadores de un PDF, con la página de cada uno.

Uso: uv run marcadores.py <archivo.pdf>

Las páginas son las del archivo, contadas desde 1: las mismas que usan `pdftotext -f`
y `pages` de Read, no las impresas en el libro. El árbol queda en
~/.cache/learn-docs/<nombre>.indice.txt y se reusa mientras sea más nuevo que el PDF.
Sale con código 3 si el PDF no tiene marcadores.
"""

import sys
from pathlib import Path

from pypdf import PdfReader

CACHE = Path.home() / ".cache" / "learn-docs"


def lineas(reader, items, nivel=0):
    for item in items:
        if isinstance(item, list):
            yield from lineas(reader, item, nivel + 1)
            continue
        try:
            pagina = reader.get_destination_page_number(item) + 1
        except Exception:
            pagina = None
        sufijo = f" (p. {pagina})" if pagina else ""
        yield "  " * nivel + item.title.strip() + sufijo


def main():
    if len(sys.argv) != 2:
        sys.exit("Uso: marcadores.py <archivo.pdf>")
    pdf = Path(sys.argv[1])
    salida = CACHE / f"{pdf.stem}.indice.txt"
    if salida.exists() and salida.stat().st_mtime > pdf.stat().st_mtime:
        print(salida.read_text(), end="")
        return
    reader = PdfReader(pdf)
    try:
        arbol = list(lineas(reader, reader.outline))
    except Exception:
        arbol = []
    if not arbol:
        print(f"{pdf.name} no tiene marcadores ({len(reader.pages)} páginas)", file=sys.stderr)
        sys.exit(3)
    texto = f"{pdf.name}, {len(reader.pages)} páginas\n" + "\n".join(arbol) + "\n"
    CACHE.mkdir(parents=True, exist_ok=True)
    salida.write_text(texto)
    print(texto, end="")


if __name__ == "__main__":
    main()
