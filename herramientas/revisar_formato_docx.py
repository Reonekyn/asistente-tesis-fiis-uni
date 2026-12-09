#!/usr/bin/env python3
"""Revisa un .docx de tesis contra el formato UNI (RR 1439-2023, estilo APA).

Uso:
  python3 herramientas/revisar_formato_docx.py mi_tesis.docx
  python3 herramientas/revisar_formato_docx.py mi_tesis.docx --json informe.json

Qué revisa (heurístico, no reemplaza la revisión humana):
  - Papel A4 y márgenes (sup/inf/der 2.54 cm, izq 3.00 cm; la plantilla usa 2.5 cm, se acepta ±0.1 cm).
  - Letra Arial; 11 pt en párrafos, 14 pt en títulos de capítulo, 9 pt dentro de tablas.
  - Interlineado doble en el cuerpo y 1.5 en tablas; texto justificado; sangría de 1.27 cm.
  - Secciones obligatorias: Resumen, Abstract, Introducción, Capítulos I-IV, Conclusiones,
    Recomendaciones, Referencias; Resumen y Abstract de 250 palabras o menos; 4+ palabras clave.
  - Extensión mínima: 70 páginas para Tesis y Trabajo de Suficiencia Profesional (RR 3549-2024, arts. 25 y 35).
  - Citas en el texto sin entrada en Referencias (APA autor-año), de forma aproximada.

Solo biblioteca estándar. El número de páginas sale de docProps/app.xml, que Word
actualiza al guardar; si el archivo no lo trae, se estima por palabras.
"""
import argparse
import json
import re
import sys
import zipfile
from collections import Counter

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
CM = 567.0  # twips por centímetro
try:
    import xml.etree.ElementTree as ET
except ImportError:  # pragma: no cover
    sys.exit("Python sin xml.etree")


def a(el, name):
    return el.get(W + name) if el is not None else None


class Estilos:
    def __init__(self, root):
        self.estilos = {}
        self.defecto_rpr = {}
        self.defecto_ppr = {}
        dd = root.find(f"{W}docDefaults")
        if dd is not None:
            self.defecto_rpr = leer_rpr(dd.find(f"{W}rPrDefault/{W}rPr"))
            self.defecto_ppr = leer_ppr(dd.find(f"{W}pPrDefault/{W}pPr"))
        self.normal = None
        for s in root.findall(f"{W}style"):
            sid = a(s, "styleId")
            nombre = a(s.find(f"{W}name"), "val") or sid
            base = a(s.find(f"{W}basedOn"), "val")
            self.estilos[sid] = {"nombre": nombre, "base": base, "tipo": a(s, "type"),
                                 "rpr": leer_rpr(s.find(f"{W}rPr")), "ppr": leer_ppr(s.find(f"{W}pPr"))}
            if a(s, "type") == "paragraph" and a(s, "default") == "1":
                self.normal = sid

    def resolver(self, sid):
        cadena, vistos = [], set()
        while sid and sid in self.estilos and sid not in vistos:
            vistos.add(sid)
            cadena.append(self.estilos[sid])
            sid = self.estilos[sid]["base"]
        rpr, ppr = dict(self.defecto_rpr), dict(self.defecto_ppr)
        for e in reversed(cadena):
            rpr.update(e["rpr"])
            ppr.update(e["ppr"])
        return rpr, ppr

    def nombre(self, sid):
        return (self.estilos.get(sid) or {}).get("nombre", sid or "")


def leer_rpr(rpr):
    d = {}
    if rpr is None:
        return d
    f = rpr.find(f"{W}rFonts")
    if f is not None and (a(f, "ascii") or a(f, "hAnsi")):
        d["fuente"] = a(f, "ascii") or a(f, "hAnsi")
    sz = rpr.find(f"{W}sz")
    if sz is not None and a(sz, "val"):
        d["tam"] = int(a(sz, "val")) / 2
    return d


def leer_ppr(ppr):
    d = {}
    if ppr is None:
        return d
    sp = ppr.find(f"{W}spacing")
    if sp is not None and a(sp, "line"):
        regla = a(sp, "lineRule") or "auto"
        d["interlineado"] = int(a(sp, "line")) / 240 if regla == "auto" else f"{int(a(sp, 'line'))/20:.0f}pt {regla}"
    jc = ppr.find(f"{W}jc")
    if jc is not None:
        d["alineacion"] = a(jc, "val")
    ind = ppr.find(f"{W}ind")
    if ind is not None:
        if a(ind, "firstLine"):
            d["sangria"] = int(a(ind, "firstLine")) / CM
        if a(ind, "hanging"):
            d["sangria_francesa"] = int(a(ind, "hanging")) / CM
    return d


def texto(p):
    return "".join(t.text or "" for t in p.iter(f"{W}t")).strip()


ROMANOS = r"(I|II|III|IV|V|VI|1|2|3|4|5|6)"


def revisar(ruta):
    z = zipfile.ZipFile(ruta)
    doc = ET.fromstring(z.read("word/document.xml"))
    est = Estilos(ET.fromstring(z.read("word/styles.xml"))) if "word/styles.xml" in z.namelist() else None
    hallazgos = []

    def h(nivel, tema, msg):
        hallazgos.append({"nivel": nivel, "tema": tema, "detalle": msg})

    # Página y márgenes (todas las secciones)
    for i, sp in enumerate(doc.iter(f"{W}sectPr"), 1):
        pg, mar = sp.find(f"{W}pgSz"), sp.find(f"{W}pgMar")
        if pg is not None:
            ancho, alto = int(a(pg, "w")) / CM, int(a(pg, "h")) / CM
            if a(pg, "orient") != "landscape" and not (abs(ancho - 21.0) < 0.2 and abs(alto - 29.7) < 0.2):
                h("error", "papel", f"Sección {i}: papel {ancho:.1f}x{alto:.1f} cm, debe ser A4 (21 x 29.7 cm).")
        if mar is not None:
            m = {k: int(a(mar, k)) / CM for k in ("top", "bottom", "left", "right") if a(mar, k)}
            esperado = {"top": 2.54, "bottom": 2.54, "left": 3.0, "right": 2.54}
            nombres = {"top": "superior", "bottom": "inferior", "left": "izquierdo", "right": "derecho"}
            for k, v in m.items():
                if abs(v - esperado[k]) > 0.1 and not (k != "left" and abs(v - 2.5) <= 0.05):
                    h("error", "márgenes", f"Sección {i}: margen {nombres[k]} {v:.2f} cm; debe ser {esperado[k]} cm.")

    # Párrafos del cuerpo
    body = doc.find(f"{W}body")
    en_tabla, en_cuadro = set(), set()
    for caja in body.iter(f"{W}txbxContent"):  # cuadros de texto (notas de la plantilla, etc.)
        for p in caja.iter(f"{W}p"):
            en_cuadro.add(p)
    for tbl in body.iter(f"{W}tbl"):
        for p in tbl.iter(f"{W}p"):
            en_tabla.add(p)
    parrafos = [p for p in body.iter(f"{W}p") if p not in en_cuadro]
    fuentes, tam_cuerpo, inter, alin, sangria, tam_tabla = Counter(), Counter(), Counter(), Counter(), Counter(), Counter()
    titulos, todo = [], []
    n_cuerpo = 0
    for p in parrafos:
        t = texto(p)
        if not t:
            continue
        todo.append(t)
        ppr_el = p.find(f"{W}pPr")
        sid = a(ppr_el.find(f"{W}pStyle"), "val") if ppr_el is not None and ppr_el.find(f"{W}pStyle") is not None else (est.normal if est else None)
        nombre_estilo = est.nombre(sid).lower() if est else ""
        rpr, ppr = est.resolver(sid) if est else ({}, {})
        ppr = dict(ppr)
        ppr.update(leer_ppr(ppr_el))
        runs = [r for r in p.iter(f"{W}r") if (r.find(f"{W}t") is not None)]
        run_props = [dict(rpr, **leer_rpr(r.find(f"{W}rPr"))) for r in runs] or [rpr]
        es_titulo = "heading" in nombre_estilo or "título" in nombre_estilo or "titulo" in nombre_estilo or nombre_estilo.startswith("toc") is False and len(t) < 90 and re.match(rf"^(cap[íi]tulo\s+{ROMANOS}\b|resumen$|abstract$|introducci[óo]n$|conclusiones$|recomendaciones$|referencias)", t, re.I)
        if nombre_estilo.startswith("toc") or "tabla de ilustraciones" in nombre_estilo or "caption" in nombre_estilo or "epígrafe" in nombre_estilo:
            continue
        if es_titulo:
            titulos.append(t)
            continue
        if p in en_tabla:
            for rp in run_props:
                if rp.get("tam"):
                    tam_tabla[rp["tam"]] += 1
            continue
        if len(t) < 40:  # rótulos cortos, pies, etc.
            continue
        n_cuerpo += 1
        for rp in run_props:
            fuentes[rp.get("fuente", "¿?")] += 1
            if rp.get("tam"):
                tam_cuerpo[rp["tam"]] += 1
        inter[ppr.get("interlineado", "¿sencillo?")] += 1
        alin[ppr.get("alineacion", "left")] += 1
        sangria[round(ppr.get("sangria", 0), 2)] += 1

    def proporcion(counter, ok):
        total = sum(counter.values()) or 1
        return sum(v for k, v in counter.items() if ok(k)) / total

    if fuentes and proporcion(fuentes, lambda k: str(k).lower().startswith("arial")) < 0.9:
        h("error", "letra", f"Se esperaba Arial en todo el texto; fuentes encontradas: {dict(fuentes.most_common(4))}.")
    if tam_cuerpo and proporcion(tam_cuerpo, lambda k: k == 11) < 0.85:
        h("error", "tamaño", f"El texto de párrafos debe ir en 11 pt; tamaños encontrados: {dict(tam_cuerpo.most_common(4))}.")
    if inter and proporcion(inter, lambda k: isinstance(k, float) and abs(k - 2.0) < 0.05) < 0.85:
        h("error", "interlineado", f"El cuerpo va a doble espacio; encontrado: {dict(inter.most_common(4))}.")
    if alin and proporcion(alin, lambda k: k in ("both", "distribute")) < 0.85:
        h("error", "alineación", f"El texto va justificado; encontrado: {dict(alin.most_common(4))}.")
    if sangria and proporcion(sangria, lambda k: abs(k - 1.27) < 0.05) < 0.7:
        h("aviso", "sangría", f"Los párrafos inician con sangría de 1.27 cm (salvo Resumen/Abstract); encontrado: {dict(sangria.most_common(4))}.")
    if tam_tabla and proporcion(tam_tabla, lambda k: k == 9) < 0.7:
        h("aviso", "tablas", f"El texto dentro de tablas va en 9 pt; encontrado: {dict(tam_tabla.most_common(4))}.")

    # Secciones obligatorias
    unido = "\n".join(titulos).lower()
    requeridas = {"Resumen": r"\bresumen\b", "Abstract": r"\babstract\b", "Introducción": r"introducci[óo]n",
                  "Conclusiones": r"conclusiones", "Recomendaciones": r"recomendaciones",
                  "Referencias": r"referencias"}
    for nombre, rx in requeridas.items():
        if not re.search(rx, unido):
            h("error", "estructura", f"No se encontró el título «{nombre}».")
    caps = set(m.group(1).upper() for m in re.finditer(rf"cap[íi]tulo\s+{ROMANOS}\b", unido, re.I))
    if len(caps) < 4:
        h("error", "estructura", f"Se esperan 4 capítulos (RR 1794-2019); se encontraron: {sorted(caps) or 'ninguno'}.")

    # Resumen / Abstract
    def bloque(inicio_rx, fin_rx):
        dentro, palabras, lineas = False, 0, []
        for t in todo:
            if not dentro and re.match(inicio_rx, t, re.I):
                dentro = True
                continue
            if dentro:
                if re.match(fin_rx, t, re.I):
                    break
                lineas.append(t)
        return lineas

    for nombre, ini, fin, clave in (("Resumen", r"^resumen$", r"^(abstract|tabla de contenido|índice|introducci)", r"^palabras?\s+clave"),
                                    ("Abstract", r"^abstract$", r"^(tabla de contenido|índice|lista de|introducci|pr[óo]logo)", r"^key\s*words")):
        lineas = bloque(ini, fin)
        if not lineas:
            continue
        cuerpo = [l for l in lineas if not re.match(clave, l, re.I)]
        n = sum(len(l.split()) for l in cuerpo)
        if n > 250:
            h("error", nombre.lower(), f"{nombre} con {n} palabras; máximo 250 (RR 1439-2023).")
        kw = [l for l in lineas if re.match(clave, l, re.I)]
        if not kw:
            h("error", nombre.lower(), f"{nombre}: no se encontraron las palabras clave/keywords.")
        else:
            lista = re.split(r"[,;]", re.sub(clave + r"\s*[:—–-]*", "", kw[0], flags=re.I))
            if len([x for x in lista if x.strip()]) < 4:
                h("error", nombre.lower(), f"{nombre}: se requieren mínimo 4 palabras clave; hay {len([x for x in lista if x.strip()])}.")
        if re.search(r"\(\s*[A-ZÁÉÍÓÚ][^()]{1,60},\s*\d{4}\s*\)", " ".join(cuerpo)):
            h("aviso", nombre.lower(), f"{nombre} parece incluir citas; la guía UNI indica que no debe llevarlas.")

    # Páginas
    paginas = None
    if "docProps/app.xml" in z.namelist():
        m = re.search(r"<Pages>(\d+)</Pages>", z.read("docProps/app.xml").decode("utf8", "ignore"))
        paginas = int(m.group(1)) if m else None
    palabras = sum(len(t.split()) for t in todo)
    if paginas is None:
        paginas = round(palabras / 250)
        fuente_pag = "estimadas por palabras"
    else:
        fuente_pag = "según Word"
    if paginas < 70:
        h("aviso", "extensión", f"{paginas} páginas ({fuente_pag}); la Tesis y el TSP deben tener mínimo 70 (RR 3549-2024).")

    # Citas vs referencias (APA autor-año, aproximado)
    texto_total = "\n".join(todo)
    idx = max(texto_total.lower().rfind("\nreferencias"), texto_total.lower().rfind("\nreferencias bibliogr"))
    cuerpo_txt, refs_txt = (texto_total[:idx], texto_total[idx:]) if idx > 0 else (texto_total, "")
    citas = set()
    for m in re.finditer(r"\(([^()]{2,120}?),\s*(\d{4})[a-z]?\)", cuerpo_txt):
        autor = re.split(r"\s+(?:y|&|et al\.?)\s*|,", m.group(1))[0].strip()
        if re.match(r"^[A-ZÁÉÍÓÚÑ][\wÁÉÍÓÚÑáéíóúñ\-]+", autor):
            citas.add((autor.split()[0], m.group(2)))
    for m in re.finditer(r"\b([A-ZÁÉÍÓÚÑ][a-záéíóúñ\-]+)(?:\s+(?:y|&)\s+[A-ZÁÉÍÓÚÑ][a-záéíóúñ\-]+|\s+et al\.)?\s+\((\d{4})[a-z]?\)", cuerpo_txt):
        citas.add((m.group(1), m.group(2)))
    faltan = sorted(f"{x} ({y})" for x, y in citas if refs_txt and not (x in refs_txt and y in refs_txt))
    if refs_txt and faltan:
        h("aviso", "citas", f"{len(faltan)} citas sin entrada aparente en Referencias: {', '.join(faltan[:15])}{' …' if len(faltan) > 15 else ''}")

    return {"archivo": ruta, "paginas": paginas, "paginas_fuente": fuente_pag, "palabras": palabras,
            "parrafos_cuerpo_revisados": n_cuerpo, "titulos_detectados": titulos[:60], "hallazgos": hallazgos}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("docx")
    ap.add_argument("--json")
    args = ap.parse_args()
    r = revisar(args.docx)
    print(f"Archivo: {r['archivo']}\nPáginas: {r['paginas']} ({r['paginas_fuente']}) · Palabras: {r['palabras']} · Párrafos de cuerpo revisados: {r['parrafos_cuerpo_revisados']}")
    if not r["hallazgos"]:
        print("Sin hallazgos de formato. Revisa igual a mano portada, numeración de páginas y tablas/figuras.")
    for x in r["hallazgos"]:
        print(f"[{x['nivel'].upper():5}] {x['tema']}: {x['detalle']}")
    if args.json:
        json.dump(r, open(args.json, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    sys.exit(1 if any(x["nivel"] == "error" for x in r["hallazgos"]) else 0)


if __name__ == "__main__":
    main()
