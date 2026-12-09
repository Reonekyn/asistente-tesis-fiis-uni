---
name: tesis-uni-formato
description: Revisa y corrige el formato de una tesis, plan o TSP según la RR 1439-2023 de la UNI (A4, márgenes, Arial, tamaños, interlineado, numeración, títulos APA, tablas y figuras, resumen ≤250 palabras, 70 páginas, referencias). Incluye un revisor automático de .docx.
---

# Formato UNI

1. Corre `python3 herramientas/revisar_formato_docx.py <archivo>.docx --json tesis/formato.json`
   (solo Python 3, sin instalar nada). Sale con código 1 si hay errores.
2. Explica cada hallazgo con la regla de `contexto/02_formato_uni.md` y cómo corregirlo en Word
   (Formato > Párrafo, Diseño > Márgenes, Estilos «Título 1/2/3», Referencias > Tabla de contenido, Saltos de sección para la numeración).
3. Revisa a mano lo que el script no ve: portada, numeración romana/arábiga por secciones, tabla de contenido actualizada,
   listas de tablas y figuras, notas de fuente, anexos titulados, hoja «Citar/How to cite».
4. Recomienda usar la plantilla `documentos_uni/04_Plantillas_Word/Plantilla_Tesis_APA_Titulo_Profesional.docx` y pegar
   el texto con «Mantener solo texto» para heredar los estilos.
5. Para generar un .docx desde Markdown (p. ej. con pandoc): `pandoc tesis.md -o tesis.docx --reference-doc=documentos_uni/04_Plantillas_Word/Plantilla_Tesis_APA_Titulo_Profesional.docx`
   y luego vuelve a correr el revisor.

Límites del script: es heurístico (detecta títulos por estilo o por texto), no ve encabezados/pies ni la numeración real
de páginas, y estima páginas por palabras si Word no guardó el conteo.
