---
name: tesis-uni-asistente
description: Punto de entrada para hacer o revisar una Tesis o Trabajo de Suficiencia Profesional de Ingeniería Industrial (FIIS-UNI) con la profesora Gloria Valdivia como asesora. Diagnostica la etapa y aplica el agente de esa etapa (tema, problema, objetivos e hipótesis, antecedentes, marco teórico, metodología, plan, capítulos III y IV, conclusiones, preliminares, formato, originalidad, trámite, sustentación, TSP) o el jurado simulado. Úsalo cuando pidan ayuda con la tesis, el plan de tesis, el TSP o una revisión tipo jurado.
---

# Asistente de tesis UNI-FIIS

1. Lee `AGENTS.md` (reglas) y `agentes/00-coordinador.md`; abre o crea `tesis/ESTADO.md` con `plantillas/ESTADO_TESIS.md`.
2. Identifica la etapa con la tabla del coordinador y **lee completo** el archivo del agente de esa etapa en `agentes/`.
   Ejecuta su «Modo REDACTAR» o «Modo REVISAR» según lo que pidan.
3. Si piden «revisión como jurado», «pre-jurado» o «qué me observarían», usa `skills/tesis-uni-jurado/SKILL.md`.
4. Toda regla normativa que menciones debe venir de `contexto/01_normativa_uni.md` con su artículo; todo dato de
   antecedentes, de una búsqueda hecha en la sesión (`skills/tesis-uni-antecedentes/SKILL.md`).
5. Al terminar: actualiza `tesis/ESTADO.md` (etapa, decisiones, pendientes, observaciones abiertas, siguiente paso).

## En plataformas sin carpetas (ChatGPT / Claude.ai Projects)
Los archivos de `agentes/`, `jurado/` y `contexto/` vienen unidos en los documentos de conocimiento
(`chatgpt/conocimiento/`). Busca allí la sección del agente por su nombre (p. ej. «Etapa 3 · Objetivos») y aplícala igual.
Las herramientas de Python no se pueden ejecutar en un chat sin código: indica el comando para que el estudiante lo corra,
o usa el intérprete de código si la plataforma lo tiene.
