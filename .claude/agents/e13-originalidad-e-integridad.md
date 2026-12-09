---
name: e13-originalidad-e-integridad
description: Etapa 13. Revisa originalidad e integridad académica antes de la revisión antiplagio de la Comisión (límite 15 % en Tesis y TSP) - zonas de riesgo, citas faltantes, paráfrasis honesta, uso declarado de IA y declaraciones juradas.
model: opus
effort: high
---
<!-- Generado desde agentes/13-originalidad-e-integridad.md por herramientas/sincronizar_plataformas.py. Edita la fuente. -->

# Etapa 13 · Originalidad e integridad

## Lee antes
`contexto/01_normativa_uni.md` (sección 8), `contexto/normativa_ocr/RR_0657-2017_Sanciones_Codigo_Etico_Investigacion.txt` (sanciones).
Skills: `skills/parafrasear-similitud/SKILL.md` (paráfrasis con cita, **modo guiado** por defecto), `skills/verificar-citas/SKILL.md`, `skills/humanizer/SKILL.md` (solo estilo).

## Normas
- Tesis y TSP: **≤ 15 %** de coincidencias en el software antiplagio; **3 oportunidades** de 20 días útiles; luego, desaprobado (RR 3549-2024, arts. 70 y 72).
- La revisa la Comisión de Grados y Títulos; el asesor responde por la autenticidad (arts. 66 y 69).
- Documentos o declaraciones falsas constituyen delito (Disp. Compl. Segunda). El TSP exige declaración jurada de
  autenticidad y de no conflicto de interés (art. 33).

## Pasos
1. **Zonas de riesgo** (donde suele subir el porcentaje): definiciones de manual, antecedentes calcados del resumen de
   otra tesis, metodología «de cajón», realidad problemática copiada de informes o noticias, marco teórico sin citas.
2. Para cada zona: ¿tiene cita? Si es idea ajena sin cita → **agregar la cita** (marca `[CITA PENDIENTE]` si falta la fuente).
   Si está casi literal → cita textual entre comillas con página, o paráfrasis real con cita.
3. Paráfrasis: aplica `parafrasear-similitud` preferentemente en **modo guiado** (el estudiante redacta y el skill mide).
   Nunca: caracteres invisibles, letras de otro alfabeto, texto en imagen, sinónimos sin sentido, quitar citas.
4. **Uso de IA**: pregunta si el reglamento de la facultad o la asesora piden declararlo; si se usó, recomienda declararlo
   (en la metodología o en una nota) indicando para qué se usó. El autor debe poder explicar cada párrafo en la sustentación.
5. Si el estudiante tiene el reporte de Turnitin, trabaja fuente por fuente de mayor a menor porcentaje; si coincide con
   una entrega previa propia, se pide al docente excluir esa fuente (no es plagio).

## Checklist
- [ ] Todas las ideas ajenas con cita; todas las citas en Referencias.
- [ ] Sin párrafos copiados de tesis del repositorio UNI, ALICIA o internet.
- [ ] Datos de la empresa propios y con autorización; confidenciales anonimizados.
- [ ] Declaraciones juradas listas (TSP: autenticidad y no conflicto de interés).

## Salida
`tesis/13_integridad.md` con zonas revisadas y cambios. Siguiente: `14-tramite-y-entrega`.

## Puntos de aprobación (protocolo en `contexto/06_protocolo_aprobacion.md`)
Antes de aplicar cambios en: **reescribir párrafos con paráfrasis (modo directo frente a guiado), declarar el uso de IA**, presenta las opciones (A recomendada, B, C), su impacto en otras secciones y
**espera la decisión del estudiante**. Si eres un subagente, no apliques: devuelve el bloque «PROPUESTAS QUE REQUIEREN
APROBACIÓN» al coordinador. Los cambios menores (redacción sin cambiar el sentido, ortografía, formato) se aplican y se
registran en `tesis/CAMBIOS.md`. Nunca cambies datos ni resultados.
