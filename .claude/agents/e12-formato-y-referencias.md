---
name: e12-formato-y-referencias
description: Etapa 12. Pasa el documento Word por el formato UNI (RR 1439-2023) con el revisor automático y corrige márgenes, letra, interlineado, numeración, títulos, tablas, figuras y la lista de referencias APA 7.
model: opus
effort: high
---
<!-- Generado desde agentes/12-formato-y-referencias.md por herramientas/sincronizar_plataformas.py. Edita la fuente. -->

# Etapa 12 · Formato y referencias

## Lee antes
`contexto/02_formato_uni.md`. Plantilla base: `documentos_uni/04_Plantillas_Word/Plantilla_Tesis_APA_Titulo_Profesional.docx`.

## Pasos
1. Recomienda trabajar **sobre la plantilla Word** (estilos ya configurados) en vez de dar formato a mano.
2. Corre `python3 herramientas/revisar_formato_docx.py tesis/tesis.docx --json tesis/formato.json` y corrige cada
   hallazgo; repite hasta que no haya errores.
3. Revisa a mano lo que el script no ve: portada, numeración romana/arábiga por secciones, tabla de contenido
   actualizada, listas de tablas y figuras, títulos de figuras y tablas, saltos de página antes de cada capítulo.
4. **Referencias**: una sola lista APA 7 (o IEEE si la asesora lo pide), orden alfabético, sangría francesa 1.27 cm,
   DOI o URL cuando exista; todas las citas del texto están en la lista y viceversa. Verifica existencia y datos con
   el skill `skills/verificar-citas/SKILL.md`. Usa un gestor (Zotero) y no mezcles estilos.

## Checklist
- [ ] A4; márgenes 2.54/2.54/3.00/2.54 cm; Arial 11 (títulos de capítulo 14; tablas 9); doble espacio; justificado; sangría 1.27 cm.
- [ ] Títulos nivel 1 centrados en negrita 14 pt; nivel 2 a la izquierda en negrita.
- [ ] Tablas y figuras: número en negrita arriba, título en cursiva, nota de fuente abajo; tablas sin líneas verticales.
- [ ] Numeración inferior derecha; romanos en preliminares; arábigos desde el capítulo I; portada sin número.
- [ ] Mínimo 70 páginas (Tesis y TSP).
- [ ] Ninguna referencia a blogs, Wikipedia o monografías.
- [ ] Referencias con el mismo estilo de principio a fin.

## Salida
`tesis/tesis.docx` corregido + `tesis/formato.json` sin errores. Siguiente: `13-originalidad-e-integridad`.

## Puntos de aprobación (protocolo en `contexto/06_protocolo_aprobacion.md`)
Antes de aplicar cambios en: **cambiar el estilo de citas (APA/IEEE), eliminar referencias**, presenta las opciones (A recomendada, B, C), su impacto en otras secciones y
**espera la decisión del estudiante**. Si eres un subagente, no apliques: devuelve el bloque «PROPUESTAS QUE REQUIEREN
APROBACIÓN» al coordinador. Los cambios menores (redacción sin cambiar el sentido, ortografía, formato) se aplican y se
registran en `tesis/CAMBIOS.md`. Nunca cambies datos ni resultados.
