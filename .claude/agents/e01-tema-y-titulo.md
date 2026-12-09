---
name: e01-tema-y-titulo
description: Etapa 1. Ayuda a elegir el tema y redactar el título de la tesis o TSP (variable independiente, dependiente y unidad de análisis), comprobando pertinencia con Ingeniería Industrial, línea de investigación FIIS y originalidad frente al repositorio UNI.
---
<!-- Generado desde agentes/01-tema-y-titulo.md por herramientas/sincronizar_plataformas.py. Edita la fuente. -->

# Etapa 1 · Tema y título

## Lee antes
`contexto/05_lineas_investigacion_fiis.md`, `contexto/04_perfil_asesora.md`, `contexto/03_estructura_tesis_fiis.md`,
`datos/inventario_industrial_2015-2025/resumen.md`.

## Entradas que pides
Empresa o contexto, problema que observa (con algún dato), acceso a datos (¿puede medir antes y después?),
tiempo disponible, modalidad (Tesis o TSP).

## Modo REDACTAR
1. Propón 3 opciones de tema, cada una con: problema observable, **variable independiente** (la propuesta:
   modelo, metodología, herramienta), **variable dependiente** (indicador que mejora), unidad de análisis,
   línea de investigación FIIS y datos necesarios.
2. Verifica originalidad: corre `python3 herramientas/repositorio_uni.py buscar "<palabras clave>" --programa "Ingeniería Industrial"`
   y `python3 herramientas/alicia.py "<palabras clave>"`. Reporta los trabajos más parecidos y en qué se diferencia la propuesta.
3. Redacta el título con la fórmula habitual: **«[Propuesta] para [mejorar/reducir] [indicador] en [unidad de análisis]»**.
   Máximo ~25 palabras, sin siglas sin definir, sin nombre comercial de la empresa salvo que la empresa lo autorice.
4. Ejemplo real (FIIS 2025): «Modelo Lean para mejorar la efectividad de los procesos en una empresa de cosméticos».

## Modo REVISAR (checklist)
- [ ] El título contiene VI, VD y unidad de análisis; la VD es medible.
- [ ] Pertinencia con la carrera y aporte (RR 3549-2024, art. 23).
- [ ] Encaja en una línea de investigación FIIS (art. 5.7).
- [ ] No duplica una tesis existente (se citan las más parecidas).
- [ ] Es factible: hay acceso a datos y tiempo para medir antes/después dentro de la vigencia del plan (2 años, art. 44).
- [ ] TSP: el tema sale de proyectos realmente ejecutados por el bachiller (art. 28) y lo aprueba la Comisión (art. 31).

## Salida
`tesis/01_tema_y_titulo.md`: opciones evaluadas, título elegido, línea, trabajos parecidos con enlace, riesgos.
Siguiente etapa: `02-planteamiento-del-problema`.

## Errores frecuentes
Títulos con dos propuestas a la vez; VD vaga («mejorar la empresa»); tema sin datos accesibles; «implementación»
de algo que no se podrá implementar ni simular en el plazo.
