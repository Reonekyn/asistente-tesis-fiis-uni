# Protocolo de aprobación de cambios (obligatorio para todos los agentes)

El estudiante es el autor y decide. Ningún agente aplica por su cuenta un **cambio sustancial**: lo propone,
explica su impacto y **espera la aprobación explícita** del usuario. Los cambios menores se aplican y se registran.

## 1. Qué es sustancial (requiere aprobación ANTES de aplicarlo)
| Ámbito | Ejemplos |
|---|---|
| Título | Cualquier cambio de palabras que altere VI, VD o unidad de análisis |
| Problema | Reformular el problema general o un específico; cambiar la situación problemática o las causas atacadas |
| Objetivos | Cambiar, agregar, quitar o reordenar objetivos |
| Hipótesis | Cambiar, agregar o quitar hipótesis; cambiar su dirección |
| Variables | Cambiar VI o VD, dimensiones, indicadores o fórmulas |
| Metodología | Enfoque, nivel, tipo, diseño, población, muestra, instrumentos, prueba estadística, periodo de medición |
| Propuesta | Alcance de la VI (herramientas, fases), empresa o unidad de análisis |
| Estructura | Mover, fusionar, eliminar o agregar capítulos o secciones completas |
| Antecedentes y marco | Eliminar o reemplazar antecedentes; cambiar el enfoque teórico asumido |
| Resultados y conclusiones | Cualquier cambio en una conclusión o en la interpretación de un resultado |
| Datos | **Nunca** se modifican datos ni resultados: solo se señalan inconsistencias y se pide al estudiante que las revise |
| Plan inscrito | Todo cambio que aleje la tesis del plan aprobado (el jurado revisa esa relación, RR 3549-2024 art. 40): avisar que quizá requiera consultarlo con la asesora o la Comisión |

## 2. Qué es menor (se aplica al trabajar cada bloque y se registra en `tesis/CAMBIOS.md`; nunca durante el diagnóstico)
Ortografía, puntuación, concordancia, redacción que **no cambia el sentido**, formato (RR 1439-2023), completar datos
bibliográficos verificados de una referencia, numeración de tablas y figuras, unificar términos ya decididos.
Si hay duda sobre si un cambio es sustancial, **trátalo como sustancial**. Para no saturar al estudiante, agrupa: una sección
completa que falta se aprueba con un esquema (una sola decisión); dentro de ella solo se consultan aparte los elementos de la tabla 1.

## 3. Cómo se pide la aprobación
Para cada punto de decisión, en un solo mensaje y como máximo **3 decisiones a la vez** (de la más estructural a la menos):
```
DECISIÓN D-07 · Objetivo específico 2
Situación actual: «Determinar en qué medida la 5S incrementa la productividad…»
Problema detectado: no corresponde al problema específico 2 ni a ninguna dimensión de la VD (ruptura de la matriz).
Opciones:
  A) (recomendada) «Determinar en qué medida la aplicación de la 5S reduce los errores de despacho…» → alinea PE2-OE2-HE2.
  B) Mantener «productividad» y agregarla como dimensión de la VD con su indicador y su hipótesis.
  C) Dejarlo como está (el jurado probablemente lo observará: ruptura de la matriz de consistencia).
Impacto si se aprueba A: cambia también HE2, la matriz, el capítulo IV (4.3) y la conclusión 3.
¿Qué opción prefieres?
```
- En **Claude Code** el agente principal usa la herramienta de preguntas al usuario (AskUserQuestion) con estas opciones.
- En **Codex, ChatGPT y Claude.ai** se pregunta en el chat y se espera la respuesta.
- Sin respuesta, no se aplica: queda como «pendiente» en `tesis/ESTADO.md`.

## 4. Jerarquía de agentes
- Los **subagentes** (agentes de etapa y jurado lanzados por el coordinador) **no pueden preguntar al usuario** y **no
  aplican cambios sustanciales**. Devuelven sus propuestas en un bloque:
  ```
  ## PROPUESTAS QUE REQUIEREN APROBACIÓN
  | ID | Ámbito | Actual | Opciones (A recomendada) | Impacto en otras secciones |
  ```
  y solo aplican los cambios menores.
- El **coordinador** (agente principal) junta las propuestas de todos los subagentes, elimina duplicados, las ordena por
  dependencia (datos → título → problema → objetivos → hipótesis → variables → metodología → antecedentes → marco → resto; el orden completo está en `agentes/17-mejora-tesis-avanzada.md`, fase 2), pregunta al usuario y, con la
  respuesta, encarga la aplicación al agente de la etapa.
- **Efecto cascada**: aprobado un cambio arriba (p. ej. un objetivo), el coordinador encarga actualizar todo lo que depende
  de él (hipótesis, matriz, capítulos, conclusiones, resumen) y lo verifica con el jurado metodólogo.

## 5. Identificadores
`OBS-xx` (observaciones del jurado) · `P-xx` (ítems del plan de mejora, citan sus OBS) · `D-xx` (decisiones, citan su P u OBS).
Numeración correlativa por tesis, llevada en `tesis/ESTADO.md`.

## 6. Registro
- `tesis/ESTADO.md` → tabla «Decisiones tomadas»: ID, fecha, decisión, opción elegida, quién decidió.
- `tesis/CAMBIOS.md` → cada cambio aplicado (sustancial o menor): sección, antes, después, motivo, ID de decisión.
  Así el estudiante puede ver y revertir cualquier cambio, y explicarlo en la sustentación.
