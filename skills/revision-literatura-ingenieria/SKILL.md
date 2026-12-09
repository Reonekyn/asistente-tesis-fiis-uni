---
name: "revision-literatura-ingenieria"
description: "Hace revisiones de literatura y estados del arte de ingeniería: estrategia de búsqueda documentada, cribado, matriz de síntesis, huecos y bibliografía anotada."
---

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