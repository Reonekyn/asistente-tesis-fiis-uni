---
name: "buscar-papers-ingenieria"
description: "Busca papers y artículos técnicos de ingeniería (journals, conferencias, preprints, reviews) en OpenAlex, Semantic Scholar, Crossref y arXiv, con datos verificados."
---

# Búsqueda de papers de ingeniería

Úsalo cuando el usuario pida "busca papers/artículos sobre...", "qué se ha publicado de...", "find papers on...", reviews, estado del arte rápido o seguir citas de un paper.

Basado en el flujo de paper-search-mcp (openags, licencia MIT) y adaptado para funcionar solo con WebFetch/WebSearch, sin instalar nada.

## Reglas no negociables

- Nunca listes papers de memoria. Cada título, autor, año, venue y DOI debe salir de una API o página consultada en esta sesión. Lo que no puedas verificar, dilo explícitamente.
- Responde en el idioma del usuario. Busca en inglés; añade español/portugués si el tema es regional (p. ej. normativa o casos en Latinoamérica).
- Marca los preprints como "no revisado por pares".

## 1. Entender la consulta

Identifica: concepto técnico exacto, rama (mecánica, eléctrica, electrónica, civil, química, materiales, minas, industrial, sistemas/software), rango de años, tipo de fuente (journal, conferencia, review, norma, tesis). Si es ambigua, haz como máximo una pregunta; si el usuario no está, asume y decláralo.

## 2. Consultas multi-ángulo (mínimo 3)

1. Término directo + sinónimos y siglas técnicas (p. ej. "LPBF" / "SLM" / "selective laser melting").
2. Mecanismo o componente habilitante: lo que hay que modelar, medir, controlar o fabricar.
3. Problema o aplicación que lo motiva (eficiencia, costo, confiabilidad, seguridad, normativa).
4. Vocabulario de disciplinas vecinas cuando aplique (p. ej. control ↔ robótica ↔ procesamiento de señales).

Codifica la consulta en la URL (espacios como %20).

## 3. Fuentes (consulta varias en paralelo)

- **OpenAlex** (mejor cobertura general; incluye IEEE, ASME, SAE, Elsevier, Springer, arXiv):
  `https://api.openalex.org/works?search=<q>&per_page=15&select=id,title,publication_year,doi,cited_by_count,primary_location,authorships,open_access,type`
  Filtros útiles: `&filter=from_publication_date:2020-01-01`, `&filter=type:review`, `&filter=cited_by_count:>50`, `&sort=cited_by_count:desc`.
- **Semantic Scholar** (trae `tldr` y PDFs abiertos):
  `https://api.semanticscholar.org/graph/v1/paper/search?query=<q>&limit=15&year=2020-&fields=title,year,venue,authors,citationCount,externalIds,openAccessPdf,tldr`
  Sin API key tiene límite de uso: si responde 429, no reintentes en bucle; sigue con las demás fuentes.
- **Crossref** (metadatos/DOI, capítulos de libro, proceedings):
  `https://api.crossref.org/works?query=<q>&rows=15&select=title,DOI,issued,container-title,author,type`
- **arXiv**: usa WebSearch `<q> site:arxiv.org` (la API export de arXiv bloquea la descarga automatizada). Categorías útiles: eess.*, cs.RO, physics.app-ph, cond-mat.mtrl-sci.
- **IEEE Xplore, ASME, ScienceDirect**: no hay acceso directo; cúbrelos con OpenAlex o WebSearch `<q> site:ieeexplore.ieee.org`.
- **Normas (ISO, ASTM, IEC, IEEE Std, NTP)**: WebSearch; avisa que el texto completo suele ser de pago.

Al usar WebFetch, pide en el prompt los campos exactos ("devuelve título, año, DOI, citas tal cual") para evitar resúmenes del contenido.

Opcional: si existe el CLI `paper-search` (p. ej. en el computador del usuario tras `uv tool install paper-search-mcp`), puedes usar `paper-search search "<q>" -n 5 -s openalex,crossref,arxiv,semantic` (salida JSON). En la nube de Cowork esas APIs suelen estar bloqueadas para la shell; ahí usa WebFetch.

## 4. Seguir el grafo de citas

Para los 1–3 papers más relevantes:
- Quién lo cita: `https://api.openalex.org/works?filter=cites:<W-id>&sort=cited_by_count:desc&per_page=10`
- Qué cita: campo `referenced_works` del registro en OpenAlex, o `https://api.semanticscholar.org/graph/v1/paper/DOI:<doi>/references?fields=title,year,citationCount`

## 5. Filtrar y ordenar

- Quita duplicados por DOI (o título normalizado).
- Prioridad: relevancia exacta al concepto > reviews recientes > alta citación > publicaciones de los últimos 5 años (salvo trabajos fundacionales).
- No amplíes a trabajos parecidos pero técnicamente distintos sin decirlo.

## 6. Entregar

Tabla: # | Título | Autores (primer autor et al.) | Año | Venue | Citas | Acceso (abierto/pago) | DOI o enlace.
Si hay más de 10, agrupa por subtema. Cierra con 2–3 líneas sobre qué cubre el conjunto, qué hueco queda y las consultas usadas.

- Acceso abierto: campo `open_access.oa_url` de OpenAlex, o Unpaywall `https://api.unpaywall.org/v2/<doi>?email=research@example.org` → `best_oa_location.url_for_pdf`.
- BibTeX: constrúyelo a partir de los metadatos de Crossref/OpenAlex (`@article` journals, `@inproceedings` conferencias, `@misc` preprints); no lo inventes.
- Ofrece: leer el texto completo de los de acceso abierto, exportar .bib, o pasar a una revisión de literatura (skill `revision-literatura-ingenieria`).