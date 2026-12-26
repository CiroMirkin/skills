#!/usr/bin/env python3
"""Arma y comprueba cada doc de learn:doc (NN-<concepto>.md). Solo usa la biblioteca estándar y curl.

  leccion.py armar <fuente.md> <NN-concepto.md> --codigo <carpeta>
      Reemplaza cada línea @@ruta/al/archivo@@ por ese archivo, relativo a --codigo
      (los ejemplos verificados, fuentes/doc/<concepto>/ejemplos).

  leccion.py comprobar <NN-concepto.md> [--codigo <carpeta>] [--sin-enlaces]
      Revisa el nombre del archivo, que el doc no mande a otro doc, que cada bloque de código
      esté en un archivo de --codigo, que no haya dependencias
      instaladas, que existan las imágenes y tengan texto alternativo, que respondan los enlaces y
      sus anclas, que no queden marcadores ni rayas largas, que no haya sección de tareas, que
      haya un escenario de decisión, con varias preguntas de 3 opciones, y que el quiz tenga 4
      opciones por pregunta. En ambos la correcta no puede ser la más larga y su respuesta ocupa
      una sola línea. Avisa, sin marcarlo como problema, si el código pasa de MAX_FRAGMENTOS
      fragmentos o de MAX_LINEAS_FRAGMENTO líneas.
      Sale con código 1 si encuentra algún problema.
"""
import argparse
import re
import subprocess
import sys
import tempfile
from pathlib import Path

SIN_VERIFICAR = {"", "text", "bash", "sh", "console", "markdown", "md", "yaml", "json"}
BLOQUE = re.compile(r"^```([^\n]*)\n(.*?)^```", re.S | re.M)
INCLUSION = re.compile(r"^@@([^@\n]+)@@$", re.M)
ORDINALES = {"primera": 0, "segunda": 1, "tercera": 2, "cuarta": 3}
ESCENARIOS = 1
MIN_PREGUNTAS_ESCENARIO = 2
TOLERANCIA_QUIZ = 6
DEPENDENCIAS = {"node_modules", ".venv", "venv", "target", "__pycache__"}
MAX_FRAGMENTOS, MAX_LINEAS_FRAGMENTO = 5, 15
NOMBRE = re.compile(r"\d{2}-[a-z0-9]+(-[a-z0-9]+)*\.md")
OTRO_DOC = re.compile(r"\b(otros? docs?|(próximo|siguiente|anterior) doc|docs? (anterior|siguiente|previo|próximo)(es|s)?|\d{2}-[a-z0-9-]+\.md)\b", re.I)


def normalizar(texto):
    return "\n".join(linea.rstrip() for linea in texto.strip("\n").splitlines())


def armar(fuente, salida, codigo):
    texto = fuente.read_text(encoding="utf-8")
    faltan = [r for r in INCLUSION.findall(texto) if not (codigo / r).is_file()]
    if faltan:
        sys.exit("no existen en --codigo: " + ", ".join(faltan))
    armado = INCLUSION.sub(lambda m: (codigo / m.group(1)).read_text(encoding="utf-8").rstrip("\n"), texto)
    salida.write_text(armado, encoding="utf-8")
    print(salida)


def revisar_codigo(md, codigo):
    archivos = []
    for ruta in (codigo.rglob("*") if codigo else []):
        if ruta.is_file() and not DEPENDENCIAS & set(ruta.relative_to(codigo).parts):
            try:
                archivos.append(normalizar(ruta.read_text(encoding="utf-8")))
            except UnicodeDecodeError:
                pass  # binarios de la compilación
    problemas, total = [], 0
    for info, cuerpo in BLOQUE.findall(md):
        partes = info.split()
        if (partes[0] if partes else "") in SIN_VERIFICAR:
            continue
        total += 1
        if not any(normalizar(cuerpo) in archivo for archivo in archivos):
            primera = normalizar(cuerpo).splitlines()[0] if cuerpo.strip() else ""
            problemas.append(f"bloque {info!r} sin archivo verificado: {primera[:70]}")
    print(f"código: {total} bloques revisados")
    return problemas


def revisar_dependencias(codigo):
    problemas = []
    for nombre in sorted(DEPENDENCIAS):
        if codigo and (codigo / nombre).exists():
            problemas.append(f"la carpeta de ejemplos trae dependencias instaladas: {nombre}")
    return problemas


def avisar_fragmentos(md):
    bloques = [c for i, c in BLOQUE.findall(md) if (i.split() or [""])[0] not in SIN_VERIFICAR]
    if len(bloques) > MAX_FRAGMENTOS:
        print(f"aviso: {len(bloques)} fragmentos de código, lo orientativo es {MAX_FRAGMENTOS}")
    for cuerpo in bloques:
        if len(cuerpo.strip().splitlines()) > MAX_LINEAS_FRAGMENTO:
            print(f"aviso: fragmento de más de {MAX_LINEAS_FRAGMENTO} líneas: {cuerpo.strip().splitlines()[0][:60]}")


def revisar_sin_tareas(md):
    return ["el doc no lleva tareas: quitar la sección ## Tareas"] if re.search(r"^## Tareas\s*$", md, re.M) else []


def revisar_aislamiento(md, nombre):
    problemas = []
    if not NOMBRE.fullmatch(nombre):
        problemas.append(f"el archivo se llama NN-<concepto>.md, en minúsculas y con guiones: {nombre}")
    prosa = BLOQUE.sub("", md)
    if re.search(r"^# \d+\. ", prosa, re.M):
        problemas.append("el orden va solo en el nombre del archivo, no en el título")
    for destino in re.findall(r"(?<!!)\[[^\]\n]*\]\(([^)\s]+)\)", prosa):
        if not re.match(r"https?://|#", destino):
            problemas.append(f"enlace a otro archivo, el doc es aislado: {destino}")
    for mencion in OTRO_DOC.finditer(re.sub(r"\]\([^)\s]+\)", "]", prosa)):
        problemas.append(f"mención a otro doc, el doc es aislado: {mencion.group(0)!r}")
    return problemas


def revisar_imagenes(md, base):
    problemas = []
    for alt, ruta in re.findall(r"!\[(.*?)\]\((.+?)\)", md):
        if not alt.strip():
            problemas.append(f"imagen sin texto alternativo: {ruta}")
        if not (base / ruta.lstrip("/")).exists():
            problemas.append(f"imagen que no existe: {ruta}")
    return problemas


def revisar_enlaces(md):
    problemas = []
    urls = sorted(set(re.findall(r"\]\((https?://[^)\s]+)\)", md)))
    with tempfile.NamedTemporaryFile() as pagina:
        for url in urls:
            base, _, ancla = url.partition("#")
            resultado = subprocess.run(
                ["curl", "-sL", "-m", "40", "-A", "Mozilla/5.0", "-o", pagina.name, "-w", "%{http_code}", base],
                capture_output=True, text=True,
            )
            if resultado.stdout != "200":
                problemas.append(f"enlace con respuesta {resultado.stdout}: {url}")
            elif ancla and not re.fullmatch(r"L\d+(-L\d+)?", ancla):
                contenido = Path(pagina.name).read_text(encoding="utf-8", errors="replace")
                if not re.search(rf'(id|name)=["\']{re.escape(ancla)}["\']', contenido):
                    problemas.append(f"ancla que no aparece en la página: {url}")
    print(f"enlaces: {len(urls)} revisados")
    return problemas


def seccion(md, titulo):
    inicio = re.search(rf"^## {titulo}\s*$", md, re.M)
    if not inicio:
        return ""
    fin = re.search(r"^## ", md[inicio.end():], re.M)
    return md[inicio.end():inicio.end() + fin.start()] if fin else md[inicio.end():]


def revisar_pregunta(etiqueta, pregunta, n_opciones, ordinales, girar=False):
    opciones = [len(o) for o in re.findall(r"^- (.+)$", pregunta, re.M)]
    ordinal = re.search(r"La correcta es la (primera|segunda|tercera|cuarta)", pregunta)
    if len(opciones) != n_opciones or not ordinal or ORDINALES[ordinal.group(1)] >= n_opciones:
        return [f"{etiqueta}: hacen falta {n_opciones} opciones y 'La correcta es la <{ordinales}>'"]
    problemas = []
    if not re.search(r"^<details(?: class=\"girar\")?><summary>[^\n]*</summary>[^\n]*</details>\s*$", pregunta, re.M):
        problemas.append(f"{etiqueta}: la respuesta va en una sola línea <details><summary>..</summary>..</details>")
    if girar and '<details class="girar">' not in pregunta:
        problemas.append(f'{etiqueta}: la respuesta del escenario lleva <details class="girar"> para que md2pdf la imprima boca abajo')
    correcta = ORDINALES[ordinal.group(1)]
    otras = opciones[:correcta] + opciones[correcta + 1:]
    if opciones[correcta] > max(otras) + TOLERANCIA_QUIZ:
        problemas.append(f"{etiqueta}: la correcta se nota por el largo ({opciones})")
    return problemas


def revisar_quiz(md):
    quiz = seccion(md, "Quiz")
    problemas = []
    for numero, pregunta in enumerate(re.split(r"\n(?=\*\*\d+\. )", quiz)[1:], 1):
        problemas += revisar_pregunta(f"quiz {numero}", pregunta, 4, "primera, segunda, tercera o cuarta")
    return problemas


def revisar_escenarios(md):
    cuerpo = seccion(md, "Decisiones")
    if not cuerpo:
        return ["falta la sección ## Decisiones"]
    escenarios = re.split(r"\n(?=### Escenario \d+\.)", cuerpo)[1:]
    problemas = []
    if len(escenarios) != ESCENARIOS:
        problemas.append(f"va {ESCENARIOS} escenario (### Escenario 1.) y hay {len(escenarios)}")
    for i, escenario in enumerate(escenarios, 1):
        partes = re.split(r"\n(?=\*\*\d+\.\d+\. )", escenario)
        if not re.search(r"\d", partes[0].split("\n", 1)[-1]):
            problemas.append(f"escenario {i}: el contexto no trae ninguna métrica ni número")
        preguntas = partes[1:]
        if len(preguntas) < MIN_PREGUNTAS_ESCENARIO:
            problemas.append(f"escenario {i}: hacen falta al menos {MIN_PREGUNTAS_ESCENARIO} preguntas (**{i}.N. ...**)")
        for j, pregunta in enumerate(preguntas, 1):
            problemas += revisar_pregunta(f"escenario {i}, pregunta {j}", pregunta, 3, "primera, segunda o tercera", girar=True)
    return problemas


def comprobar(doc, codigo, sin_enlaces):
    md = doc.read_text(encoding="utf-8")
    problemas = (revisar_aislamiento(md, doc.name) + revisar_codigo(md, codigo) + revisar_dependencias(codigo) + revisar_sin_tareas(md)
                 + revisar_imagenes(md, doc.parent) + revisar_escenarios(md) + revisar_quiz(md))
    avisar_fragmentos(md)
    if not sin_enlaces:
        problemas += revisar_enlaces(md)
    prosa = BLOQUE.sub("", md)
    if re.search("[—–]", prosa):
        problemas.append("quedan rayas largas en la prosa")
    if INCLUSION.search(md):
        problemas.append("quedan marcadores @@ sin reemplazar")
    if "[falta dato]" in md:
        problemas.append("queda algún [falta dato]")
    for problema in problemas:
        print("PROBLEMA:", problema)
    print(f"{len(problemas)} problemas")
    return 1 if problemas else 0


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="accion", required=True)
    a = sub.add_parser("armar")
    a.add_argument("fuente", type=Path)
    a.add_argument("salida", type=Path)
    a.add_argument("--codigo", type=Path, required=True)
    c = sub.add_parser("comprobar")
    c.add_argument("doc", type=Path)
    c.add_argument("--codigo", type=Path)
    c.add_argument("--sin-enlaces", action="store_true")
    args = ap.parse_args()
    if args.accion == "armar":
        armar(args.fuente, args.salida, args.codigo)
    else:
        sys.exit(comprobar(args.doc, args.codigo, args.sin_enlaces))


if __name__ == "__main__":
    main()
