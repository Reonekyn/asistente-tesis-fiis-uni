#!/usr/bin/env python3
"""Extrae el texto de una tesis en .docx o .pdf a Markdown simple, con títulos y tablas,
para que los agentes puedan leer un borrador avanzado completo.

Uso:
  python3 herramientas/extraer_texto.py tesis/tesis.docx              # crea tesis/tesis.md
  python3 herramientas/extraer_texto.py borrador.pdf --salida tesis/borrador.md

- .docx: solo biblioteca estándar. Conserva títulos (estilos Título/Heading) y tablas.
- .pdf: necesita `pypdf`. Si no está instalado:  uv run --with pypdf python3 herramientas/extraer_texto.py archivo.pdf
  (o `pip install pypdf`). Un PDF escaneado sin texto requiere OCR.
"""
import argparse
import os
import re
import sys
import zipfile
import xml.etree.ElementTree as ET

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"


def texto_p(p):
    partes = []
    for el in p.iter():
        if el.tag == W + "t" and el.text:
            partes.append(el.text)
        elif el.tag == W + "tab":
            partes.append("\t")
        elif el.tag in (W + "br", W + "cr"):
            partes.append("\n")
    return "".join(partes).strip()


def nivel_titulo(p, estilos):
    ppr = p.find(W + "pPr")
    if ppr is None:
        return 0
    ps = ppr.find(W + "pStyle")
    nombre = (estilos.get(ps.get(W + "val"), ps.get(W + "val")) if ps is not None else "").lower()
    m = re.search(r"(heading|t[íi]tulo)\s*(\d)", nombre)
    if m:
        return int(m.group(2))
    ol = ppr.find(W + "outlineLvl")
    if ol is not None and ol.get(W + "val", "").isdigit():
        return int(ol.get(W + "val")) + 1
    return 0


def docx_a_md(ruta):
    z = zipfile.ZipFile(ruta)
    estilos = {}
    if "word/styles.xml" in z.namelist():
        for s in ET.fromstring(z.read("word/styles.xml")).findall(W + "style"):
            n = s.find(W + "name")
            estilos[s.get(W + "styleId")] = n.get(W + "val") if n is not None else s.get(W + "styleId")
    body = ET.fromstring(z.read("word/document.xml")).find(W + "body")
    lineas = []
    for el in body:
        if el.tag == W + "p":
            t = texto_p(el)
            if not t:
                continue
            n = nivel_titulo(el, estilos)
            lineas.append(("#" * min(n, 6) + " " + t) if n else t)
        elif el.tag == W + "tbl":
            filas = []
            for tr in el.iter(W + "tr"):
                celdas = [" ".join(texto_p(p) for p in tc.iter(W + "p")).replace("|", "/").strip() for tc in tr.iter(W + "tc")]
                filas.append("| " + " | ".join(celdas) + " |")
            if filas:
                ncol = filas[0].count("|") - 1
                filas.insert(1, "|" + "---|" * ncol)
                lineas.append("\n".join(filas))
    return "\n\n".join(lineas) + "\n"


def pdf_a_md(ruta):
    try:
        import pypdf
    except ImportError:
        sys.exit("Falta pypdf. Ejecuta:  uv run --with pypdf python3 herramientas/extraer_texto.py " + ruta)
    r = pypdf.PdfReader(ruta)
    paginas = []
    vacias = 0
    for i, p in enumerate(r.pages, 1):
        t = (p.extract_text() or "").strip()
        if not t:
            vacias += 1
        paginas.append(f"<!-- página {i} -->\n{t}")
    if vacias > len(r.pages) / 2:
        print(f"Aviso: {vacias} de {len(r.pages)} páginas sin texto; el PDF parece escaneado y necesita OCR.", file=sys.stderr)
    return "\n\n".join(paginas) + "\n"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("archivo")
    ap.add_argument("--salida")
    a = ap.parse_args()
    ext = os.path.splitext(a.archivo)[1].lower()
    md = docx_a_md(a.archivo) if ext == ".docx" else pdf_a_md(a.archivo) if ext == ".pdf" else sys.exit("Solo .docx o .pdf")
    salida = a.salida or os.path.splitext(a.archivo)[0] + ".md"
    with open(salida, "w", encoding="utf-8") as f:
        f.write(md)
    print(f"{salida}: {len(md.split())} palabras")


if __name__ == "__main__":
    main()
