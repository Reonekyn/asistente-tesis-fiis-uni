---
name: e11-preliminares
description: Etapa 11. Redacta y revisa las páginas preliminares - portada con ORCID, hoja Citar/How to cite, resumen y abstract (≤250 palabras, sin citas, 4+ palabras clave), introducción, dedicatoria, agradecimientos y prólogo.
model: opus
effort: high
---
<!-- Generado desde agentes/11-preliminares.md por herramientas/sincronizar_plataformas.py. Edita la fuente. -->

# Etapa 11 · Preliminares (se redactan al final)

## Lee antes
`contexto/02_formato_uni.md` (preliminares), la tesis completa.

## Modo REDACTAR
1. **Portada**: Universidad Nacional de Ingeniería · Facultad de Ingeniería Industrial y de Sistemas · TESIS (o
   TRABAJO DE SUFICIENCIA PROFESIONAL) · título · «Para obtener el título profesional de Ingeniero(a) Industrial» ·
   «Elaborado por» nombre completo + **ORCID** · «Asesor(a)» abreviatura del mayor grado + nombre completo + **ORCID**
   (el de la profesora Valdivia es 0000-0003-4997-2452; confirma su grado con ella) · LIMA – PERÚ · año.
2. **Citar/How to cite**: referencia de la propia tesis en APA 7 y en IEEE.
3. **Resumen** (≤250 palabras, sin citas): tema y objetivo, hipótesis, método (enfoque, diseño, muestra, instrumentos,
   prueba), resultados principales con cifras, conclusión. **Palabras clave**: mínimo 4.
4. **Abstract**: traducción fiel del resumen + **Keywords** (mínimo 4). Revisa términos técnicos en inglés.
5. **Introducción**: contexto, problema, objetivo, justificación breve, método y **descripción de cada capítulo**. Sin resultados detallados.
6. Dedicatoria y agradecimientos opcionales, en hojas separadas. Prólogo opcional (lo usa la tesis FIIS 2025).

## Modo REVISAR (checklist)
- [ ] Resumen y Abstract ≤250 palabras cada uno, sin citas, mismas cifras que el capítulo IV.
- [ ] ≥4 palabras clave y keywords equivalentes.
- [ ] Portada con ORCID de autor y asesor y la modalidad correcta.
- [ ] La introducción describe la estructura real del documento.
- [ ] Numeración romana en preliminares (portada sin número).
- Verificación automática: `python3 herramientas/revisar_formato_docx.py tesis.docx` (cuenta palabras del resumen y palabras clave).

## Salida
`tesis/11_preliminares.md`. Siguiente: `12-formato-y-referencias`.

## Puntos de aprobación (protocolo en `contexto/06_protocolo_aprobacion.md`)
Antes de aplicar cambios en: **resumen y abstract finales, nombre exacto del título profesional, datos de la portada**, presenta las opciones (A recomendada, B, C), su impacto en otras secciones y
**espera la decisión del estudiante**. Si eres un subagente, no apliques: devuelve el bloque «PROPUESTAS QUE REQUIEREN
APROBACIÓN» al coordinador. Los cambios menores (redacción sin cambiar el sentido, ortografía, formato) se aplican y se
registran en `tesis/CAMBIOS.md`. Nunca cambies datos ni resultados.
