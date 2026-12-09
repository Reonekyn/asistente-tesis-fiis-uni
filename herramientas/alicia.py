#!/usr/bin/env python3
"""Busca tesis y artículos de TODAS las universidades del Perú en ALICIA (CONCYTEC).

ALICIA reúne los repositorios institucionales peruanos (PUCP, UNMSM, UNI, ULima,
UDEP, UP, etc.). Sirve para los antecedentes nacionales.

Ejemplos:
  python3 herramientas/alicia.py "lean manufacturing productividad"
  python3 herramientas/alicia.py "gestión de inventarios" --tipo bachelorThesis --limite 50 --csv antecedentes.csv

Solo usa la biblioteca estándar de Python 3.
ALICIA no siempre trae el resumen: ábrelo en el enlace del repositorio de origen.
"""
import argparse
import csv
import json
import re
import urllib.parse
import urllib.request

API = "https://alicia.concytec.gob.pe/vufind/api/v1/search"
CAMPOS = ["id", "title", "formats", "dcDateIssued", "publishDate", "urls", "institutions",
          "dcContributorAdvisor", "authors", "thesisDegreeName"]


def buscar(consulta, limite=30, tipo=None, pagina=1):
    params = [("lookfor", consulta), ("type", "AllFields"), ("limit", str(limite)), ("page", str(pagina))]
    params += [("field[]", c) for c in CAMPOS]
    if tipo:
        params.append(("filter[]", f'format:"{tipo}"'))
    url = API + "?" + urllib.parse.urlencode(params)
    with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "kit-tesis-uni/1.0"}), timeout=60) as r:
        d = json.load(r)
    regs = []
    for x in d.get("records", []):
        autores = list(((x.get("authors") or {}).get("primary") or {}).keys())
        url_origen = ((x.get("urls") or [{}])[0]).get("url", "")
        regs.append({
            "anio": ((x.get("dcDateIssued") or x.get("publishDate") or [""])[0])[:4],
            "tipo": (x.get("formats") or [""])[0],
            "institucion": ", ".join(x.get("institutions") or []) or re.sub(r"https?://(www\.)?", "", url_origen).split("/")[0],
            "titulo": x.get("title", ""),
            "autores": autores,
            "asesor": x.get("dcContributorAdvisor") or [],
            "url": url_origen,
            "id_alicia": x.get("id"),
        })
    return d.get("resultCount", 0), regs


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("consulta")
    ap.add_argument("--limite", type=int, default=30)
    ap.add_argument("--tipo", help="bachelorThesis, masterThesis, doctoralThesis, article")
    ap.add_argument("--csv")
    ap.add_argument("--json")
    a = ap.parse_args()
    total, regs = buscar(a.consulta, a.limite, a.tipo)
    print(f"{total} resultados en ALICIA (mostrando {len(regs)})")
    for r in regs:
        print(f"{r['anio']} | {r['tipo'][:14]:14} | {r['institucion'][:12]:12} | {r['titulo'][:100]} | {r['url']}")
    if a.json:
        json.dump(regs, open(a.json, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    if a.csv:
        with open(a.csv, "w", newline="", encoding="utf-8-sig") as f:
            w = csv.writer(f)
            w.writerow(["anio", "tipo", "institucion", "titulo", "autores", "asesor", "url"])
            for r in regs:
                w.writerow([r["anio"], r["tipo"], r["institucion"], r["titulo"], "; ".join(r["autores"]), "; ".join(r["asesor"]), r["url"]])


if __name__ == "__main__":
    main()
