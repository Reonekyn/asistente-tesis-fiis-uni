#!/usr/bin/env python3
"""Pasa a texto todos los documentos del kit para que cualquier agente pueda leerlos.

Recorre documentos_uni/ y datos/asesora_gloria_valdivia/pdf_acceso_abierto/ y escribe en textos/
(con la misma estructura de carpetas):
  .pdf  → .txt  (texto del PDF; si está escaneado y hay macOS, OCR con herramientas/ocr_macos.swift)
  .docx → .md   (herramientas/extraer_texto.py)
  .html → .txt
Genera textos/INDICE.md con método, páginas y palabras de cada archivo.

Uso: uv run --with pypdf python3 herramientas/generar_textos.py   (o con pypdf instalado)
Los textos OCR pueden tener errores de lectura: ante cualquier duda, manda el documento original.
"""
import html
import os
import re
import shutil
import subprocess
import sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(RAIZ, "herramientas"))
from extraer_texto import docx_a_md  # noqa: E402

try:
    import pypdf
except ImportError:
    sys.exit("Falta pypdf: uv run --with pypdf python3 herramientas/generar_textos.py")

ORIGENES = ["documentos_uni", "datos/asesora_gloria_valdivia/pdf_acceso_abierto"]
DESTINO = os.path.join(RAIZ, "textos")
OCR_BIN = os.path.join(RAIZ, "herramientas", ".ocr_macos")


def ocr_disponible():
    if os.path.exists(OCR_BIN):
        return True
    if shutil.which("swiftc"):
        r = subprocess.run(["swiftc", "-O", os.path.join(RAIZ, "herramientas", "ocr_macos.swift"), "-o", OCR_BIN], capture_output=True)
        return r.returncode == 0
    return False


def pdf(ruta, salida):
    previo = os.path.join(RAIZ, "contexto", "normativa_ocr", os.path.splitext(os.path.basename(ruta))[0] + ".txt")
    r = pypdf.PdfReader(ruta)
    if os.path.exists(previo):  # OCR ya hecho antes
        shutil.copy(previo, salida)
        return "OCR (reutilizado)", len(r.pages)
    paginas = [(p.extract_text() or "").strip() for p in r.pages]
    chars = sum(len(p) for p in paginas)
    if chars / max(len(paginas), 1) < 150 and ocr_disponible():
        try:
            subprocess.run([OCR_BIN, ruta, salida], capture_output=True, check=True, timeout=30 * len(paginas) + 60)
            return "OCR", len(paginas)
        except subprocess.TimeoutExpired:
            return "SIN TEXTO (OCR excedió el tiempo)", len(paginas)
    with open(salida, "w", encoding="utf-8") as f:
        f.write("\n\n".join(f"===== Página {i} =====\n{t}" for i, t in enumerate(paginas, 1)))
    return ("texto del PDF" if chars else "SIN TEXTO (requiere OCR)"), len(paginas)


def main():
    filas = []
    for origen in ORIGENES:
        for base, _, archivos in os.walk(os.path.join(RAIZ, origen)):
            for a in sorted(archivos):
                ruta = os.path.join(base, a)
                rel = os.path.relpath(ruta, RAIZ)
                ext = os.path.splitext(a)[1].lower()
                if ext not in (".pdf", ".docx", ".html"):
                    continue
                destino_dir = os.path.join(DESTINO, os.path.relpath(base, RAIZ))
                os.makedirs(destino_dir, exist_ok=True)
                salida = os.path.join(destino_dir, os.path.splitext(a)[0] + (".md" if ext == ".docx" else ".txt"))
                if os.path.exists(salida) and os.path.getsize(salida) > 200 and "--rehacer" not in sys.argv:
                    filas.append((rel, os.path.relpath(salida, RAIZ), "ya convertido", "-", len(open(salida, encoding="utf-8").read().split())))
                    continue
                try:
                    if ext == ".pdf":
                        metodo, pags = pdf(ruta, salida)
                    elif ext == ".docx":
                        open(salida, "w", encoding="utf-8").write(docx_a_md(ruta))
                        metodo, pags = "docx", "-"
                    else:
                        t = open(ruta, encoding="utf-8", errors="ignore").read()
                        t = re.sub(r"(?is)<(script|style).*?</\1>", " ", t)
                        t = html.unescape(re.sub(r"<[^>]+>", "\n", t))
                        open(salida, "w", encoding="utf-8").write(re.sub(r"\n\s*\n+", "\n", t))
                        metodo, pags = "html", "-"
                    palabras = len(open(salida, encoding="utf-8").read().split())
                except Exception as e:  # noqa: BLE001
                    metodo, pags, palabras = f"ERROR: {e}", "-", 0
                filas.append((rel, os.path.relpath(salida, RAIZ), metodo, pags, palabras))
                print(f"{metodo:24} {pags!s:>4} p {palabras:7d} palabras  {rel}", flush=True)
    with open(os.path.join(DESTINO, "INDICE.md"), "w", encoding="utf-8") as f:
        f.write("# Textos de todos los documentos del kit\n\nGenerado por `herramientas/generar_textos.py`. "
                "Los textos marcados OCR pueden tener errores de lectura: ante cualquier duda, manda el original.\n\n"
                "| Documento original | Texto | Método | Páginas | Palabras |\n|---|---|---|---|---|\n")
        for o, t, m, p, w in filas:
            f.write(f"| `{o}` | `{t}` | {m} | {p} | {w} |\n")
    print("Listo:", len(filas), "documentos")


if __name__ == "__main__":
    main()
