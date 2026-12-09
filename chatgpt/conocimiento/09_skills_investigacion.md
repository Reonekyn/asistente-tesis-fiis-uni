# Skills de búsqueda, revisión de literatura y verificación de citas



## ── Archivo: skills/buscar-papers-ingenieria/SKILL.md ──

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


## ── Archivo: skills/revision-literatura-ingenieria/SKILL.md ──

# Revisión de literatura / estado del arte (ingeniería)

Úsalo cuando pidan "estado del arte", "revisión de literatura", "marco teórico", "related work", "survey" o una síntesis de lo publicado sobre un tema técnico.

## Reglas

- Ningún paper, dato numérico ni conclusión de memoria: todo sale de fuentes consultadas en esta sesión.
- Distingue siempre lo leído en texto completo de lo leído solo en el resumen ("solo resumen").
- Documenta la búsqueda para que sea reproducible.

## 1. Alcance (confirmar con el usuario si está presente)

- Pregunta de investigación en forma: sistema/problema → método o tecnología → comparación (si aplica) → métrica de desempeño.
- Criterios de inclusión/exclusión: años, idiomas, tipo (journal, conferencia, review, tesis, normas), experimental vs. numérico, escala (laboratorio, piloto, industrial).
- Profundidad: rápida (15–25 papers) o completa (40+).
- Formato de referencias: IEEE por defecto en ingeniería; APA u otro si lo piden.

## 2. Búsqueda

Sigue el método del skill `buscar-papers-ingenieria` (OpenAlex, Semantic Scholar, Crossref, arXiv vía WebSearch; consultas multi-ángulo; seguir citas de los papers clave). Registra en un log cada consulta: fuente, cadena exacta, filtros, fecha, nº de resultados.

## 3. Cribado

1. Elimina duplicados (DOI).
2. Cribado por título/resumen contra los criterios; anota la razón de cada exclusión.
3. Lleva el conteo tipo PRISMA: identificados → sin duplicados → cribados → incluidos.

## 4. Extracción (por paper incluido)

Objetivo · Método (experimental / numérico-FEM-CFD / analítico / revisión) · Sistema, material o equipo · Condiciones de ensayo o simulación · Métricas y resultados clave con sus números y unidades · Limitaciones declaradas · Nivel de lectura (texto completo / solo resumen).

Para texto completo usa versiones de acceso abierto (OpenAlex `open_access.oa_url`, Semantic Scholar `openAccessPdf`, Unpaywall). Si no hay acceso, trabaja con el resumen y márcalo.

## 5. Síntesis

- Matriz comparativa (papers × variables clave).
- Agrupa por temas o enfoques; para cada uno: consenso, contradicciones y su posible causa (condiciones, escala, método).
- Tendencias por año y por grupo de investigación si es relevante.
- Huecos y oportunidades concretas de investigación o aplicación.
- No promedies ni compares números obtenidos bajo condiciones incomparables sin advertirlo.

## 6. Verificación antes de entregar

Pasa todas las referencias por el skill `verificar-citas` (existencia, metadatos, retracciones y que cada afirmación esté respaldada por su fuente).

## 7. Entrega

Por defecto como documento (Claude Docs), con secciones:
1. Pregunta y alcance
2. Estrategia de búsqueda (tabla del log) y conteo de cribado
3. Matriz de síntesis
4. Discusión por temas
5. Huecos y oportunidades
6. Bibliografía anotada (2–3 líneas por paper: aporte y relevancia)
7. Referencias en el formato pedido

Ofrece además un archivo .bib construido con metadatos de Crossref/OpenAlex. Si el usuario pide Word/PDF/LaTeX, entrega en ese formato.


## ── Archivo: skills/verificar-citas/SKILL.md ──

# Verificación de citas y referencias

Úsalo cuando pidan revisar las referencias de un documento (paper, tesis, informe técnico, propuesta), cuando sospechen referencias inventadas, o como último paso de una revisión de literatura.

## Reglas

- Nunca "corrijas" una referencia inventando datos. Si no existe, búscale un candidato real y preséntalo como sugerencia, con su DOI verificado.
- Di claramente lo que no pudiste verificar y por qué (sin acceso, API caída, sin DOI).
- Al usar WebFetch, pide los campos exactos que necesitas comparar.

## 1. Extraer

Lee el documento (docx, pdf, .bib, LaTeX o texto pegado). Para cada referencia: autores, título, año, venue, volumen/páginas, DOI. Para cada cita en el texto: la afirmación concreta que se apoya en ella.

## 2. Existencia y metadatos

- Con DOI: `https://api.crossref.org/works/<doi>` y/o `https://api.openalex.org/works/doi:<doi>?select=id,title,publication_year,authorships,primary_location,is_retracted,open_access`
- Sin DOI: `https://api.crossref.org/works?query.bibliographic=<referencia completa>&rows=3&select=title,DOI,issued,container-title,author` y OpenAlex `works?search=<título>`.
- Compara: título (coincidencia de términos clave), primer autor, año (±1 por publicación online anticipada), venue. Clasifica: Coincide / Discrepancia menor (indica cuál) / No encontrada.

## 3. Retracciones y avisos

OpenAlex `is_retracted`; en Crossref revisa `update-to` / `relation` (retracciones, correcciones, erratas). Si hay retracción, márcala como problema crítico.

## 4. Fidelidad de la afirmación

Para cada afirmación citada, lee el resumen (Semantic Scholar `abstract`/`tldr` o OpenAlex `abstract_inverted_index`) y, si hay acceso abierto, la sección relevante del texto completo. Veredicto:
- **Respaldada**: la fuente dice lo mismo (cita la frase de apoyo, breve).
- **Parcial**: matiz distinto, condiciones diferentes, número no coincide.
- **No respaldada**: la fuente no dice eso o dice lo contrario.
- **No verificable**: sin acceso al texto necesario.

Atención en ingeniería: unidades, condiciones de ensayo, escala (laboratorio vs. industrial) y si el resultado es experimental o simulado.

## 5. Formato

Revisa consistencia con el estilo pedido (IEEE: numeración por orden de aparición; APA: autor-año, orden alfabético), referencias citadas pero no listadas y listadas pero no citadas.

## 6. Informe

Tabla: # | Referencia (corta) | Existe | Metadatos | Retractada | Afirmación | Veredicto | Corrección sugerida.
Arriba, un resumen con conteos (verificadas, con discrepancias, no encontradas, no respaldadas, no verificables) y los problemas críticos primero. Si el usuario lo pide, aplica las correcciones en el documento en su formato original.
