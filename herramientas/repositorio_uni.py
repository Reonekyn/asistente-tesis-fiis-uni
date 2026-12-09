#!/usr/bin/env python3
"""Busca tesis en el Repositorio Institucional de la UNI (DSpace, API pública).

Solo usa la biblioteca estándar de Python 3. No necesita usuario ni clave.

Ejemplos:
  python3 herramientas/repositorio_uni.py buscar "lean manufacturing" --desde 2018
  python3 herramientas/repositorio_uni.py buscar "inventarios" --programa "Ingeniería Industrial" --csv salida.csv
  python3 herramientas/repositorio_uni.py asesor "Valdivia Camacho, Gloria Esther" --json asesor.json
  python3 herramientas/repositorio_uni.py asesores Valdivia          # buscar cómo figura un asesor
  python3 herramientas/repositorio_uni.py ficha 20.500.14076/28640   # metadatos completos y PDF
  python3 herramientas/repositorio_uni.py descargar 20.500.14076/28640 --carpeta fuentes/

Notas:
- Solo descarga PDF de acceso abierto. Los restringidos (candado) no se pueden
  descargar: solo se consultan en físico en la Biblioteca Central.
- No guarda DNI de autores ni asesores aunque el repositorio los publique.
"""
import argparse
import csv
import json
import os
import re
import sys
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request

API = "https://repositorio.uni.edu.pe/server/api"
UA = {"Accept": "application/json", "User-Agent": "kit-tesis-uni/1.0"}


def get(url, intentos=3):
    for k in range(intentos):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code < 500 or k == intentos - 1:
                raise
            time.sleep(3 * (k + 1))
        except Exception:
            if k == intentos - 1:
                raise
            time.sleep(2)


def vals(m, k):
    return [x["value"].strip() for x in m.get(k, []) if x.get("value", "").strip()]


def uno(m, k):
    v = vals(m, k)
    return v[0] if v else None


def normalizar(it):
    """Convierte un ítem DSpace en un registro limpio (sin DNI)."""
    m = it["metadata"]
    anio = uno(m, "dc.date.issued")
    oc = uno(m, "dc.subject.ocde")
    return {
        "id": it.get("handle"),
        "uuid": it.get("uuid"),
        "url": f"https://repositorio.uni.edu.pe/handle/{it.get('handle')}",
        "titulo": uno(m, "dc.title"),
        "autores": vals(m, "dc.contributor.author"),
        "anio": int(anio[:4]) if anio and anio[:4].isdigit() else None,
        "asesor": vals(m, "dc.contributor.advisor"),
        "orcid_asesor": uno(m, "renati.advisor.orcid"),
        "jurados": vals(m, "renati.juror"),
        "tipo_trabajo": uno(m, "dc.description.uri"),
        "grado": uno(m, "thesis.degree.name"),
        "programa": uno(m, "thesis.degree.discipline"),
        "facultad": uno(m, "thesis.degree.grantor"),
        "area_ocde": oc.split("#")[-1] if oc else None,
        "palabras_clave": vals(m, "dc.subject"),
        "resumen": uno(m, "dc.description.abstract"),
        "licencia": uno(m, "dc.rights.uri"),
    }


def buscar(consulta, desde=None, hasta=None, programa=None, maximo=200):
    """Búsqueda de texto completo en metadatos, con filtros opcionales."""
    q = consulta
    if programa:
        q = f'({consulta}) AND thesis.degree.discipline:"{programa}"'
    params = {"query": q, "dsoType": "ITEM", "size": 100, "sort": "dc.date.issued,DESC"}
    if desde or hasta:
        params["f.dateIssued"] = f"[{desde or 1900} TO {hasta or 2100}],equals"
    out, pagina = [], 0
    while len(out) < maximo:
        params["page"] = pagina
        d = get(f"{API}/discover/search/objects?{urllib.parse.urlencode(params)}")["_embedded"]["searchResult"]
        objs = d["_embedded"]["objects"]
        out += [normalizar(o["_embedded"]["indexableObject"]) for o in objs]
        pagina += 1
        if pagina >= d["page"]["totalPages"]:
            break
    return out[:maximo], d["page"]["totalElements"]


def por_asesor(nombre):
    out, pagina = [], 0
    while True:
        q = urllib.parse.urlencode({"filterValue": nombre, "size": 100, "page": pagina})
        d = get(f"{API}/discover/browses/advisor/items?{q}")
        out += [normalizar(i) for i in d.get("_embedded", {}).get("items", [])]
        pagina += 1
        if pagina >= d["page"]["totalPages"]:
            return out


def listar_asesores(texto):
    """Recorre el índice de asesores y devuelve los nombres que contienen `texto`."""
    texto = texto.lower()
    out, pagina = [], 0
    while True:
        d = get(f"{API}/discover/browses/advisor/entries?size=100&page={pagina}")
        for e in d.get("_embedded", {}).get("entries", []):
            if texto in e["value"].lower():
                out.append((e["value"], e["count"]))
        pagina += 1
        if pagina >= d["page"]["totalPages"]:
            return out


def item_por_handle(handle):
    handle = handle.replace("https://repositorio.uni.edu.pe/handle/", "").strip("/")
    return get(f"{API}/pid/find?id={urllib.parse.quote(handle, safe='/')}")


def archivos(uuid):
    res = []
    for b in get(f"{API}/core/items/{uuid}/bundles")["_embedded"]["bundles"]:
        if b["name"] != "ORIGINAL":
            continue
        for x in get(f"{API}/core/bundles/{b['uuid']}/bitstreams?size=50")["_embedded"]["bitstreams"]:
            res.append({"nombre": x["name"], "bytes": x.get("sizeBytes"),
                        "url": f"{API}/core/bitstreams/{x['uuid']}/content"})
    return res


def acceso(uuid):
    try:
        return get(f"{API}/core/items/{uuid}/accessStatus").get("status")
    except Exception:
        return None


def slug(s, n=70):
    s = unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore").decode()
    return re.sub(r"[^A-Za-z0-9]+", "_", s).strip("_")[:n]


def guardar(registros, json_path=None, csv_path=None):
    if json_path:
        with open(json_path, "w", encoding="utf-8") as f:
            json.dump(registros, f, ensure_ascii=False, indent=2)
        print(f"JSON: {json_path}")
    if csv_path:
        cols = ["anio", "titulo", "autores", "asesor", "tipo_trabajo", "programa", "palabras_clave", "url"]
        with open(csv_path, "w", newline="", encoding="utf-8-sig") as f:
            w = csv.writer(f)
            w.writerow(cols)
            for r in registros:
                w.writerow([("; ".join(r[c]) if isinstance(r[c], list) else r[c]) for c in cols])
        print(f"CSV: {csv_path}")


def imprimir(registros):
    for r in registros:
        print(f"{r['anio']} | {(r['tipo_trabajo'] or '')[:12]:12} | {r['titulo'][:95]} | {', '.join(r['asesor'])[:30]} | {r['url']}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    b = sub.add_parser("buscar", help="buscar por palabras")
    b.add_argument("consulta")
    b.add_argument("--desde", type=int)
    b.add_argument("--hasta", type=int)
    b.add_argument("--programa", help='p. ej. "Ingeniería Industrial"')
    b.add_argument("--maximo", type=int, default=100)
    a = sub.add_parser("asesor", help='trabajos de un asesor, nombre exacto: "Apellidos, Nombres"')
    a.add_argument("nombre")
    s = sub.add_parser("asesores", help="buscar cómo figura un asesor en el índice")
    s.add_argument("texto")
    f = sub.add_parser("ficha", help="metadatos completos, acceso y archivos de un handle")
    f.add_argument("handle")
    d = sub.add_parser("descargar", help="descargar los PDF de acceso abierto de un handle")
    d.add_argument("handle")
    d.add_argument("--carpeta", default="fuentes")
    for p in (b, a):
        p.add_argument("--json")
        p.add_argument("--csv")
    args = ap.parse_args()

    if args.cmd == "buscar":
        regs, total = buscar(args.consulta, args.desde, args.hasta, args.programa, args.maximo)
        print(f"{total} resultados (mostrando {len(regs)})")
        imprimir(regs)
        guardar(regs, args.json, args.csv)
    elif args.cmd == "asesor":
        regs = sorted(por_asesor(args.nombre), key=lambda r: (r["anio"] or 0))
        print(f"{len(regs)} trabajos")
        imprimir(regs)
        guardar(regs, args.json, args.csv)
    elif args.cmd == "asesores":
        for nombre, n in listar_asesores(args.texto):
            print(f"{n:4d}  {nombre}")
    elif args.cmd == "ficha":
        it = item_por_handle(args.handle)
        r = normalizar(it)
        r["acceso"] = acceso(it["uuid"])
        r["archivos"] = [x["nombre"] for x in archivos(it["uuid"])]
        print(json.dumps(r, ensure_ascii=False, indent=2))
    elif args.cmd == "descargar":
        it = item_por_handle(args.handle)
        r = normalizar(it)
        if acceso(it["uuid"]) != "open.access":
            sys.exit("Este trabajo es de acceso restringido: no se puede descargar; consúltalo en la Biblioteca Central.")
        os.makedirs(args.carpeta, exist_ok=True)
        for x in archivos(it["uuid"]):
            destino = os.path.join(args.carpeta, f"{r['anio']}_{slug(r['titulo'])}__{slug(x['nombre'], 30)}.pdf")
            try:
                urllib.request.urlretrieve(x["url"], destino)
                print("descargado:", destino)
            except urllib.error.HTTPError as e:
                print(f"no disponible ({e.code}): {x['nombre']}")


if __name__ == "__main__":
    main()
