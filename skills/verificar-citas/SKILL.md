---
name: "verificar-citas"
description: "Verifica referencias y citas: que existan (DOI), metadatos correctos, sin retracciones y que respalden lo afirmado. Úsalo antes de entregar un paper, tesis o informe."
---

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