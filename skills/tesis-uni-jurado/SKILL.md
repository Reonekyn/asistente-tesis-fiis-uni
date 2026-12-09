---
name: tesis-uni-jurado
description: Jurado simulado para un plan de tesis, una tesis o un TSP de la FIIS-UNI (o una parte, como la matriz de consistencia o un capítulo). Corre cinco revisores independientes (presidente, especialista, metodólogo, formato, citas), consolida sus observaciones sin duplicados en un informe con dictamen simulado y prepara la matriz de levantamiento. Úsalo antes de enviar algo a la asesora o al jurado real.
---

# Jurado simulado (FIIS-UNI)

El jurado real lo integran el **Decano o su representante (preside)**, un **docente especialista** y el **asesor**
(RR 3549-2024, art. 39). Este skill lo simula con cinco revisores para anticipar observaciones. **No sustituye** al
jurado ni a la asesora, no pone nota y nunca habla en nombre de personas reales.

## Regla: el jurado no cambia el documento
Los revisores solo observan y proponen. Las correcciones sustanciales se proponen como decisiones y se aplican solo
con aprobación del estudiante (`contexto/06_protocolo_aprobacion.md`).

## 0. No bloquees la revisión
Para una revisión de jurado **no hace falta** el diagnóstico completo del coordinador. Si faltan datos (modalidad,
etapa, quién pide), **declara supuestos al inicio del informe** («Se asume: plan de tesis, Ingeniería Industrial,
lo pide el tesista») y sigue. Pregunta solo si sin ese dato la revisión no tiene sentido.

## 1. Entradas y alcance
- Documento completo (docx, pdf, md) **o una parte** (la matriz pegada en el chat, un capítulo). Revisa solo lo que
  llegó: cada rol que no tenga material escribe una línea «Sin material para revisar en este rol» y no inventa observaciones.
- Modalidad: **plan**, **tesis** o **TSP**. Si existe, el plan inscrito (art. 40) y las observaciones reales previas.
- Checklists de etapa que también se aplican según la modalidad:
  - **Plan**: Modo REVISAR de `agentes/03`, `agentes/06` y `agentes/07`.
  - **Tesis**: `agentes/03`, `08`, `09`, `10` y `11`.
  - **TSP**: `agentes/16`, `10` y `11`.

## 2. Revisión independiente con los cinco roles (`jurado/`)
`J1-presidente.md` · `J2-especialista.md` · `J3-metodologo.md` · `J4-revisor-formato.md` · `J5-revisor-citas.md`
- **Si puedes lanzar subagentes** (Claude Code): uno por rol **en paralelo** (`.claude/agents/jurado-*.md`,
  `revisor-*.md`), cada uno sin ver la salida de los otros.
- **Si no puedes** (Codex, ChatGPT, Claude.ai, o ya eres un subagente): aplica los roles **uno por uno**, revisando
  desde cero en cada rol, sin arrastrar conclusiones del anterior.
- Cada rol propone **hasta 5 preguntas** de sustentación.
- Si hay .docx: `python3 herramientas/revisar_formato_docx.py <archivo> --json <salida>/formato.json` para J4.

## 3. Consolidación (rol J1)
Une observaciones repetidas, elimina las que no tengan fundamento, ordena FONDO→FORMA y OBLIGATORIA→SUGERIDA y numera OBS-01…

**Criterio del dictamen simulado**
| Dictamen | Cuándo |
|---|---|
| **OBSERVADO** | Hay al menos una observación de FONDO OBLIGATORIA |
| **CONFORME CON OBSERVACIONES** | No hay FONDO OBLIGATORIAS, pero sí FORMA OBLIGATORIAS |
| **CONFORME** | No hay ninguna observación OBLIGATORIA (puede haber sugeridas) |

La meta «casi perfecta» del coordinador exige **CONFORME**.

## 4. Salida
Usa `plantillas/informe_observaciones_jurado.md`: supuestos, dictamen, tabla de observaciones, matriz reconstruida (J3),
cálculos verificados (J2), verificación de fuentes (J5), las **10 preguntas** más probables (elegidas entre las de los roles)
y la matriz de levantamiento vacía.
- Guárdalo en `tesis/jurado_simulado_<AAAA-MM-DD>.md`. **Si no puedes escribir en `tesis/`** (repositorio de solo lectura,
  chat sin archivos), entrégalo en la respuesta o en la carpeta que indique el usuario.
- Actualiza `tesis/ESTADO.md` (observaciones abiertas) si puedes escribir.

## 5. Sin internet
J5 y `verificar-citas` necesitan Crossref, OpenAlex o Semantic Scholar. Sin acceso: marca cada referencia como
«no verificable en esta sesión», no la des por buena ni por falsa, y deja al estudiante los comandos o enlaces para verificarla.

## Calidad de una observación
Ubicación exacta · problema concreto · fundamento (artículo, regla metodológica o técnica) · tipo y prioridad · cómo levantarla.
Ejemplo: «OBS-04 · Cap. I, 1.6.2 · El objetivo específico 2 mide "satisfacción" pero la hipótesis 2 habla de "tiempo de
atención" · Ruptura de la matriz de consistencia · FONDO · OBLIGATORIA · Alinear OE2 y HE2 con la dimensión "tiempo de atención" y su indicador.»
