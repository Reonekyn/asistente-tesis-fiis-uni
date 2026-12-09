---
name: "revision-sistematica-prisma-agentes"
description: "Hace revisiones sistemáticas PRISMA 2020 con mapeo y bibliometría usando agentes (cribado doble, adjudicación, extracción con citas), MCP de papers y entrega LaTeX/Word/Excel."
---

# Revisión sistemática PRISMA con agentes — guía paso a paso

Flujo completo para hacer, sobre cualquier tema, una revisión sistemática informada según PRISMA 2020, con mapeo sistemático y análisis bibliométrico opcionales. El trabajo de volumen lo hacen agentes de modelos de lenguaje con controles cruzados; el coordinador diseña, adjudica, calcula y redacta. Se entrega un artículo (LaTeX, PDF, Word con el mismo formato, PDF para Turnitin), un Excel suplementario con fórmulas, el protocolo, los prompts, el código, los datos, un libro de verificación humana, un informe de debilidades y un zip. Todo en el idioma del usuario.

Sigue las fases en orden. Cada fase tiene objetivo, pasos, archivos que produce y criterio de cierre. No pases a la siguiente sin cumplir el criterio de cierre.

---

## 1. Principios que no se negocian

1. **Nada inventado.** Ningún número, nombre, correo, ORCID, DOI, cita, fecha ni afirmación sin fuente. Si falta un dato (correo de un coautor, financiamiento, revista), se pregunta. Nunca se completa "por patrón" (p. ej., deducir correos institucionales).
2. **Solo se cita lo leído en texto completo.** Una referencia leída solo por título o resumen no se cita. Cada afirmación atribuida a una fuente se coteja contra su texto completo; si no se pudo leer, se quita la cita y la afirmación se elimina o se apoya en una fuente leída.
3. **Todo número sale de código.** Se calcula con scripts sobre archivos, se guarda en JSON o CSV y el texto se coteja contra esos archivos. Si cambia un dato de entrada, se recalcula todo lo que depende de él.
4. **Cada decisión deja rastro.** Cita literal verificada por programa, un archivo por lote, prompts guardados, marcas de tiempo, registro de cambios del adjudicador.
5. **Las conclusiones no exceden la evidencia recuperada.** Se dicen las bases, los criterios, lo excluido por diseño (literatura gris, normas, manuales) y la cobertura medida. Las recomendaciones propias se marcan como propuesta de los autores.
6. **Acceso legal.** Textos completos solo por acceso abierto legítimo o por el acceso institucional del usuario, uno por uno y a ritmo moderado. Nunca Sci-Hub, LibGen ni copias de terceros no autorizadas (si una herramienta las ofrece, quedan desactivadas). No se resuelven CAPTCHAs ni se insiste ante verificaciones de robot.
7. **Credenciales.** Las claves de API nunca pasan por el chat: van en variables de entorno o en el llavero del sistema del usuario y las usan scripts que él ejecuta. No se escriben claves en archivos que se compartan.
8. **Declarar la IA.** El artículo dice qué modelo hizo cada etapa y si hubo o no verificación humana. Sin verificación humana, es la primera limitación.
9. **El usuario decide lo irreversible.** Borrar archivos del usuario, enviar algo a terceros o publicar requiere su permiso explícito.

---

## 2. Antes de empezar: qué preguntar y qué decidir

Pregunta en **un solo mensaje** (con opciones si hay herramienta de preguntas) lo que no puedas decidir:

- Tema, alcance y marco (PICO, PCC o SPIDER), ámbitos o sectores, periodo, idiomas.
- Preguntas de investigación. Si no las hay, propón 3–4: qué métodos o intervenciones existen; en qué contextos; qué evidencia de validez o efecto hay; cómo evoluciona la producción.
- Autores en orden, ORCID, correos reales, afiliación con dirección, autor de correspondencia.
- Formato (IEEE general, APA, plantilla de una revista) y revista de destino si existe.
- Financiamiento y conflictos de intereses.
- Si habrá verificación humana y quién la hará.
- Qué acceso tienen a textos completos (institucional o solo abierto).
- Dónde guardar las entregas (carpeta conectada del usuario).

Decisiones por defecto si el usuario no responde: PRISMA 2020 + PRISMA-S, sin restricción de idioma, artículos de revista y de congreso, fuentes Scopus + OpenAlex + PubMed (+ IEEE Xplore en ingeniería, + SciELO para América Latina), formato IEEE general, entrega en el idioma del usuario. Escríbelas como supuestos.

---

## 3. Herramientas de búsqueda y texto completo

- **paper-search-mcp** (si está conectado): búsqueda en OpenAlex, Crossref, PubMed, arXiv, Semantic Scholar, CORE, Europe PMC, DOAJ; consulta de Unpaywall para hallar la versión de acceso abierto; descarga con `download_with_fallback` solo de fuentes legítimas. Configurar `PAPER_SEARCH_MCP_UNPAYWALL_EMAIL` con el correo del usuario. No sirve para Scopus ni Web of Science, e IEEE/ACM no están implementados.
- **Scopus, Web of Science, IEEE Xplore:** exportaciones del usuario o API con su clave guardada localmente.
- **OpenAlex:** búsqueda complementaria y metadatos bibliométricos (afiliaciones, citas, referencias, palabras clave).
- **Crossref y Retraction Watch:** metadatos, referencias formateadas y retracciones (`update-to`, `relation`).
- **Semantic Scholar batch API:** completar resúmenes truncados y describir listas de referencias.
- **Unpaywall:** `api.unpaywall.org/v2/<DOI>?email=<correo del usuario>` para localizar la versión abierta.
- **Navegador con acceso institucional del usuario:** solo para textos cerrados que el usuario autorice, uno por uno.

---

## 4. Estructura de carpetas

Crea esta estructura (los nombres pueden cambiar, la separación no):

```
rs/
  00_diagnostico/        notas iniciales, lista PRISMA de lo existente
  01_protocolo/          protocolo (fuente, docx, pdf), ecuaciones.json, conjunto de referencia, versiones
  02_busqueda/raw/       exportaciones crudas por base
  02_busqueda/           registros_unicos.json, conteos.json, duplicados
  03_cribado/            criterios_cribado.md, piloto/, lotes_A/, lotes_B/, res_A/, res_B/,
                         adjudicacion/{lotes,res}, auditoria/{lotes,res}, decision_final.json
  04_mapa/               libro_codigos.md, prompts, lotes_C1/C2, res_C1/C2, kappa
  05_texto_completo/     raw/ft/ (pdf/html), txt/, estado/, evidencia/{lotes,res,verif}, prompts
  06_bibliometria/       metadatos OpenAlex, redes
  07_analisis/           mapa.csv, evidencia.csv, tablas/, figuras/, resultados_*.json
  07_suplementario/      Material_suplementario.xlsx
  08_manuscrito/         articulo.tex, refs/{claves.json,referencias_formateadas.json}, builds
  08_verificacion/       retracciones, sensibilidad independiente, verificación de referencias
  09_cierre/             informe de debilidades, verificación humana, respuesta a observaciones
  scripts/               todo el código
```

Los temporales de cada agente van en una carpeta propia (`/tmp/<rol>_<NN>/`), nunca en carpetas compartidas.

---

## 5. Agentes: roles, reglas y plantilla de prompt

### Roles

| Rol | Modelo | Qué hace |
|---|---|---|
| Coordinador | mayor (tú) | protocolo, lotes, scripts, cálculos, casos difíciles, redacción, entregas; no delega la redacción final ni las cifras del resumen |
| Cribadores A y B | menor | cribado independiente por título y resumen |
| Tercer revisor | mayor | resuelve desacuerdos y dudosos, con confianza |
| Auditor | mayor | revisa a ciegas una muestra de consensos |
| Codificadores C1 y C2 | menor | codifican el mapa (C2 solo la muestra doble) |
| Extractores E1 y E2 | menor | extracción de texto completo (E2 en la muestra doble) |
| Adjudicador de extracción | mayor | revisa con el texto completo los estudios con evidencia exigente |
| Juez de elegibilidad | mayor | conjunto de referencia independiente, a ciegas del cribado |
| Verificadores de referencias | menor o mayor | leen el texto completo de cada referencia y cotejan afirmaciones |
| Revisor crítico | mayor, contexto nuevo | revisa el manuscrito sin haber visto el trabajo |

### Reglas para lanzar agentes

- Lotes de 50–150 registros (cribado, mapa) o 10–15 estudios (texto completo). Un archivo de entrada y uno de salida por lote.
- Lanza en paralelo los lotes independientes (varias llamadas en el mismo mensaje). Espera los resultados; no rehagas tú lo delegado.
- **Independencia:** A y B no ven la salida del otro; C2 y E2 no ven la de C1 y E1. Si un agente accede a la salida del otro, ese registro sale del cálculo de κ y se declara.
- **Estrategias distintas:** A recibe orden fijo y evalúa inclusión primero; B recibe orden aleatorio y evalúa exclusión primero.
- Cada agente escribe su salida **con Python, no a mano**, y la valida antes de terminar: una línea por id, claves exactas, códigos válidos, citas como subcadena exacta.
- Cada agente responde con una sola línea de conteos. Si falta un lote o falla la validación, relanza solo ese lote.
- Guarda todos los prompts en la carpeta de la fase; van al zip final.

### Plantilla general de prompt de agente

```
Eres el <ROL> de una revisión sistemática sobre <TEMA>. Trabaja solo con archivos locales (no uses internet).
Todo archivo temporal o script tuyo va en /tmp/<rol>_<NN>/ (créalo); no uses otras carpetas compartidas ni ejecutes scripts ajenos.
1. Lee COMPLETAS las reglas: <RUTA_REGLAS> (incluidas las aclaraciones finales).
2. Lee el lote: <RUTA_LOTE> (campos: ...).
3. Para CADA registro <TAREA, con el orden de evaluación y qué hacer si no se puede decidir>.
4. Escribe con Python (no a mano) <RUTA_SALIDA>: una línea JSON por registro con las claves exactas {...}.
   <definición de cada clave y valores permitidos>
5. Verifica con Python que hay una línea por cada id del lote, que los códigos son válidos y que cada cita es subcadena exacta de <texto fuente>. Corrige lo que falle.
Responde al final solo con una línea: "<rol> <NN>: n=…, <conteos>".
```

Las plantillas específicas están en la sección 8.

---

## 6. Fases

### Fase 0. Diagnóstico y arranque

**Objetivo:** saber qué existe y qué falta.

1. Si el usuario trae un borrador, léelo entero y haz una lista PRISMA 2020 de qué ítems cumple y cuáles no.
2. Revisa su carpeta conectada (si la hay): protocolos, exportaciones, plantillas.
3. Haz las preguntas de la sección 2 y crea la lista de tareas con las fases.

**Cierre:** preguntas respondidas o supuestos escritos; lista de tareas visible.

### Fase 1. Protocolo (antes de la búsqueda definitiva)

**Objetivo:** fijar las reglas antes de ver los resultados.

1. Redacta: antecedentes, preguntas, diseño, criterios de elegibilidad (I1–In de inclusión; E1–En de exclusión aplicando el **primer** código que corresponda, con un código para retractados), fuentes, estrategia, gestión de registros, cribado, extracción, calidad, síntesis, bibliometría y plan de enmiendas.
2. Arma la ecuación por bloques: B1 (métodos o intervención), B2 (ámbito o población), B3 (desenlace). Incluye sinónimos, variantes y términos en otros idiomas si aplica.
3. **Conjunto de referencia de diseño:** 20–30 estudios primarios elegibles tomados de revisiones previas. Corre la ecuación, mide cuántos recupera y ajusta términos. Declara que este conjunto sirvió para ajustar y que su sensibilidad es optimista.
4. Prueba la ecuación en cada base (piloto) y ajústala (p. ej., una base con pocos registros puede usar solo B1 AND B2).
5. Genera el protocolo v1.0 (docx y pdf) con fecha y hora. Guarda las ecuaciones en `ecuaciones.json`.
6. Desde aquí, cada cambio es una **enmienda numerada** (fecha, sección, cambio, motivo) en un anexo, y una **desviación** en el artículo. Conserva la versión original sin tocar.

**Cierre:** protocolo v1.0 guardado antes de la búsqueda definitiva; sensibilidad del conjunto de diseño calculada.

### Fase 2. Búsqueda y gestión de registros

**Objetivo:** recuperar, unificar y dejar trazado todo lo encontrado.

1. Ejecuta la búsqueda definitiva en todas las fuentes el mismo día. Guarda las exportaciones crudas, la ecuación exacta, los campos, los filtros, la fecha y los conteos (PRISMA-S).
2. Normaliza a un esquema común: `{id, doi, title, abstract, authors, source, year, doctype, lang, base}`.
3. Aplica filtros de tipo de documento por base y cuenta lo retirado.
4. Deduplica en tres pasadas: DOI normalizado; título normalizado + año; título normalizado + año ±1. Conserva el registro con el resumen más largo y la lista de bases.
5. Completa resúmenes ausentes o truncados (Semantic Scholar batch, página del editor) y márcalos para recribar.
6. Asigna un id estable (`R00001…`) y guarda `registros_unicos.json` y `conteos.json`.

**Cierre:** identificados, retirados por tipo, duplicados por pasada y únicos cuadran exactamente.

### Fase 3. Cribado por título y resumen

**Objetivo:** decidir la inclusión con dos revisores independientes y un tercero.

1. Escribe `criterios_cribado.md`: criterios, códigos, ejemplos de casos límite y qué hacer sin resumen.
2. **Piloto:** 50–60 registros con A y B. Calcula κ, revisa los desacuerdos y añade aclaraciones al final de los criterios (versión 1.1, con hora). El piloto va antes del cribado completo.
3. Arma los lotes: A en orden fijo, B en orden aleatorio (semilla fija).
4. Lanza A y B en paralelo (plantillas 8.1 y 8.2). Valida las salidas con un script: ids completos, códigos válidos, citas presentes en el registro.
5. Clasifica: consenso (ambos incluyen o ambos excluyen), desacuerdo, incluir/dudoso, dudoso/dudoso. Todo lo que no es consenso va al tercer revisor (plantilla 8.3), en lotes con las decisiones y notas de A y B.
6. **Auditoría ciega:** muestra estratificada de consensos (p. ej., 200 excluidos y 100 incluidos, por base) revisada sin conocer la decisión (plantilla 8.4). Si el auditor es del mismo tipo de modelo, declara que mide coherencia interna y no exactitud.
7. Calcula: κ de Cohen (pasa/excluye y tres categorías), acuerdo, κ de la auditoría, cota superior de Clopper-Pearson al 95 % cuando no hay falsos excluidos, inclusiones del tercer revisor con confianza baja.
8. **Retracciones:** consulta Crossref (`update-to`, `relation`) y Retraction Watch para los DOI incluidos; pasa los retractados a su código de exclusión y recalcula.
9. Guarda `decision_final.json`: `{id: {decision, codigo, via, confianza}}`.

**Cierre:** cada registro tiene decisión final; los números del flujo PRISMA cuadran; κ calculados.

### Fase 4. Diseño en dos niveles (si el volumen es grande)

Si los incluidos superan lo que se puede extraer en texto completo, adopta un diseño en dos niveles: **nivel 1**, mapa codificado desde título y resumen; **nivel 2**, revisión con texto completo de los estudios que cumplen un criterio de selección (p. ej., declaran validación externa o efecto). Fecha la decisión, regístrala como enmienda y declárala como posterior a conocer el volumen.

### Fase 5. Mapa (nivel 1)

**Objetivo:** caracterizar todos los incluidos con un libro de códigos explícito.

1. Escribe `libro_codigos.md` con cada campo, sus valores permitidos y ejemplos:
   - ámbito por **actividad estudiada** (no por la empresa anfitriona), subámbito, país del estudio;
   - peligros o variables; nombre del método; **todas las familias** y **una familia principal** (regla para híbridos: la del componente que el estudio presenta como aporte);
   - etapas del proceso ("control" = el estudio propone o determina controles, no que los implementó);
   - tipo de aporte (aplica, desarrolla, compara, valida), fuentes de datos, participación de los afectados;
   - tipo de validación e indicadores binarios (compara métodos, informa métricas, validación externa, efecto) con definiciones operativas;
   - "no_reporta" siempre distinto de "no" o "no_aplica".
2. Lanza C1 sobre todos y C2 sobre una muestra aleatoria del 25 % estratificada (plantilla 8.5). Valida códigos y citas.
3. Calcula κ por campo (para listas, κ medio por categoría). Resuelve las diferencias de la muestra con el tercer revisor o con una regla escrita.
4. Define la selección para el nivel 2 (p. ej., validación externa o efecto según cualquiera de los dos codificadores) y calcula su κ. Declara el sesgo de seleccionar por lo que dice el resumen.
5. Guarda `mapa.csv` uniendo codificación y metadatos.

**Cierre:** mapa completo y validado; κ por campo; lista del nivel 2.

### Fase 6. Texto completo

**Objetivo:** conseguir y verificar los textos del nivel 2 por vía legal.

1. Para cada DOI intenta, en orden: Unpaywall, PubMed Central, Europe PMC, arXiv, repositorio institucional, editor en acceso abierto, paper-search-mcp (`download_with_fallback`, sin Sci-Hub). Si el usuario autoriza su acceso institucional, se abre uno por uno en su navegador, sin forzar bloqueos.
2. Guarda el archivo en `raw/ft/<id>.pdf|html` y el estado de cada intento en `estado/*.jsonl` (obtenido, fallo, acceso restringido, verificación de robot; con nota).
3. Convierte a texto (`pdftotext -layout` o extracción de HTML) y **verifica automáticamente**: título coincide; hay cuerpo (métodos o resultados), conclusiones y referencias; no hay marcas de acceso restringido. Lo que no pasa cuenta como no recuperado.
4. Compara recuperados y no recuperados (acceso abierto, año, familia, ámbito) e infórmalo.

**Cierre:** cada estudio del nivel 2 tiene estado final; los no recuperados quedan para extracción desde el resumen, informada aparte como límite superior.

### Fase 7. Extracción por dimensiones

**Objetivo:** registrar por separado cada tipo de evidencia, con reglas únicas. Nunca una variable única de "validado sí/no".

1. Escribe `formulario_evidencia.md` con estas dimensiones, cada una `{valor: si|no, cita, nota}`:
   - **aplicación ilustrativa:** el método se aplica a un caso sin contraste externo;
   - **validación interna:** ajuste al mismo conjunto, partición o validación cruzada de los mismos datos, o los mismos expertos que construyeron el método (con tipo);
   - **concordancia:** entre personas, método frente a personas o entre sistemas (con estadístico);
   - **criterio independiente:** desenlaces reales no usados para construir el método, medición directa del mismo fenómeno u observación independiente (con tipo);
   - **convergencia:** comparación con otro método o con escenarios diseñados por los autores;
   - **generalización:** el método ya construido se prueba en otro sitio, población o periodo;
   - **efecto**, en cuatro subtipos: desempeño en tarea educativa o experimental; desempeño operativo del método en condiciones reales; implementación verificada de controles; resultados observados (incidentes, lesiones, conductas, exposición medida). Campos comunes: qué se aplica (el método o un control o tecnología), naturaleza (observado, estimado por el modelo, reevaluación con el mismo método), diseño (grupo control concurrente, comparación concurrente no equivalente, serie temporal, antes-después sin control, sin línea base, transversal, experimento) y resultado con cifras;
   - **métrica principal:** nombre, valor, tarea y conjunto de evaluación;
   - alcance por actividad y nota general.
2. Reglas únicas (escríbelas en el formulario y en el prompt del adjudicador):
   - **R1** Un criterio usado para construir, calibrar o ajustar el método es validación interna, no criterio independiente.
   - **R2** Generalización solo si el texto dice explícitamente que se usaron datos de otro sitio o periodo.
   - **R3** La concordancia debe decir entre quiénes y con qué estadístico.
   - **R4** Solo lo observado es efecto. La reducción de un puntaje recalculado con el mismo método, o estimada por el propio modelo, no es efecto (se registra aparte).
   - **R5** Separar el efecto del método del efecto de un control o tecnología.
   - **R6** Ámbito por la actividad estudiada.
   - **R7** Métrica principal = resultado principal del método propuesto en su conjunto de evaluación principal (no línea base, no modelos comparados, no ablación); en pares antes-después, el valor con el método. Anotar el tipo de conjunto.
3. Lanza el extractor en lotes de 10–15 estudios con el texto completo (plantilla 8.6). Si hay doble extracción del 25 %, calcula κ por campo.
4. Envía a adjudicación todo estudio con alguna dimensión exigente (criterio, generalización, concordancia), con efecto declarado o con discrepancias (plantilla 8.7). Registra cada cambio con justificación.
5. Consolida con un script: versión final por estudio; aplica R4 (pone en "no" los subtipos de efecto si la naturaleza no es observada); calcula indicadores derivados: efecto observado cualquiera, efecto operativo del método, evidencia confirmada (criterio o generalización o efecto observado), solo ilustrativa o interna.
6. Script de citas: para cada dimensión positiva comprueba que la cita está en el texto y busca su página en el PDF.

**Cierre:** `evidencia.csv` y tabla de citas con 100 % de citas encontradas; conteos por dimensión, familia y ámbito.

### Fase 8. Calidad y riesgo de sesgo

1. Elige la herramienta según el diseño: MMAT 2018 (mixtos; sin puntuación global), PROBAST (modelos predictivos), ROBINS-I (efectos no aleatorizados), RoB 2 (ensayos), JBI u otras si aplica.
2. Si usas una lista complementaria (fuente de datos, reproducibilidad, validación independiente, sensibilidad, limitaciones), defínela en el protocolo.
3. Informa el perfil por criterio y declara los desajustes de la herramienta con los diseños.

### Fase 9. Síntesis y análisis

1. Si no hay desenlace común: síntesis sin metaanálisis informada con SWiM (guía de reporte, no de conducción). Agrupa por dimensión de evidencia y, dentro, por familia y ámbito; cuenta estudios por dimensión.
2. Métricas: mediana y RIC solo dentro de la misma métrica y el mismo tipo de conjunto de evaluación (mínimo 3 estudios); nunca combinar tareas distintas.
3. Efectos: tabla por grupo (aplicación del método en condiciones reales; tarea educativa o experimental; control o tecnología; no contados como efecto) con ámbito, familia, subtipos, diseño y resultado. Nunca combinar magnitudes.
4. Proporciones con IC de Wilson al 95 %.
5. Tendencias: serie anual y regresión logística sobre el año (OR por año). No afirmes "la producción crece más rápido que la evidencia" sin este análisis.
6. Sensibilidad del nivel 1: excluir confianza baja, adjudicados, sin resumen, una fuente de indexación y el año parcial; familia principal frente a cualquier familia; modelo logístico con familia, fuente, país, año y ámbito.
7. **Sensibilidad independiente de la búsqueda:** toma las referencias de 4–6 revisiones recientes que no usaste para ajustar la ecuación; descríbelas con Semantic Scholar; filtra periodo y tipo; juzga la elegibilidad a ciegas del cribado (plantilla 8.8); mide cuántos elegibles recuperó la búsqueda y cuántos incluyó el cribado; describe qué tipo de estudios se pierde.
8. Guarda los resultados en `resultados_*.json` y tablas CSV.

### Fase 10. Bibliometría (si aplica)

1. Enriquece con OpenAlex: afiliaciones, país del primer autor y de todos, fuente, citas, referencias, palabras clave, acceso abierto.
2. Indicadores: crecimiento anual compuesto (compruébalo con el subconjunto indexado en Scopus), países por afiliación (separados del país donde se aplicó el estudio), colaboración internacional (MCP), núcleo de Bradford, productividad de autores, más citados.
3. Red de coocurrencia de palabras clave normalizadas (frecuencia mínima declarada, fuerza de asociación).
4. Acoplamiento bibliográfico entre documentos con un mínimo de referencias, coseno de Salton, umbral y mínimo de referencias compartidas declarados; componente principal.
5. Comunidades con Louvain en 100 semillas: partición de mayor modularidad, ARI medio entre corridas y Jaccard medio de cada comunidad con su mejor correspondencia. Una estabilidad alta no valida la etiqueta.
6. Etiquetas: palabras clave más frecuentes + los 6 documentos con mayor grado interno + títulos más citados; escribe una justificación por comunidad; marca como exploratorias las inestables o heterogéneas; informa los documentos en comunidades menores y la cobertura respecto del corpus.
7. Mapa temático (centralidad y densidad, medianas como cortes). Si adaptas las medidas a documentos, dilo. Cuadrantes: motor, básico, nicho, periférico. Un mapa estático no permite decir "emergente o en declive".
8. Figuras: flujo PRISMA, producción anual por ámbito y familia, países, evidencia por familia, calidad, mapa temático. Etiquetas legibles, leyenda fuera del dibujo, sin recortes.

### Fase 11. Manuscrito

1. Escribe en LaTeX con la plantilla elegida: preámbulo en el idioma (babel), decimales con coma si corresponde, columnas de tabla con ancho fijo, figuras desde la carpeta de análisis.
2. Estructura:
   - **Título** con diseño y periodo; autores con ORCID y correos reales debajo del título.
   - **Resumen** dentro del límite (contándolo como Word), con método, cobertura, cifras principales y conclusión circunscrita; palabras clave.
   - **Introducción:** magnitud del problema con la fuente más reciente leída; límites conocidos de los métodos; justificación de unir ámbitos (qué comparten, en qué difieren, qué aporta); revisiones previas y vacío; **objetivo general**; preguntas; aportes.
   - **Métodos:** diseño y guías (PRISMA y SWiM como guías de reporte); cronología con horas; fuentes y estrategia con tabla; sensibilidad (conjuntos de diseño e independiente); deduplicación; criterios; cribado con modelos; codificación; selección y extracción por dimensiones; calidad; síntesis; bibliometría; desviaciones numeradas.
   - **Resultados** en el orden de las preguntas: flujo PRISMA y cobertura; concordancia (tabla); producción; métodos; contextos; evidencia del nivel 1 con serie temporal; evidencia del nivel 2 (tabla de dimensiones por familia, tabla de métricas por conjunto, tabla de efectos por grupo); calidad; estructura intelectual (tabla de comunidades).
   - **Discusión:** hallazgos principales circunscritos; comparación con revisiones previas; implicaciones para la práctica, la investigación y el diseño de herramientas (marcadas como propuesta); limitaciones (IA sin verificación humana, cobertura, selección por resumen, texto completo parcial, herramientas de calidad, taxonomía, bibliometría, protocolo).
   - **Conclusiones** que repiten el alcance.
   - **Disponibilidad de datos** y **financiamiento y conflictos** según lo que diga el usuario.
3. Bibliografía: `claves.json` (clave → DOI o entrada manual), formateo desde Crossref con correcciones manuales verificadas, numeración por orden de primera cita. Comprueba que no quedan claves sin usar ni citas sin entrada.
4. Compila con pdflatex dos veces; revisa los avisos de cajas desbordadas y corrige anchos de tabla.
5. Genera también el **PDF sin referencias** (para Turnitin) y el **Word con el mismo formato del PDF**:
   - preprocesa el LaTeX: numera tablas (romanos) y figuras antes de pandoc, resuelve las referencias cruzadas, convierte `table*`/`figure*` en flotantes simples con marcas de sección ancha, convierte `paragraph*` en texto en cursiva y reemplaza fórmulas de un símbolo por texto;
   - convierte con pandoc a docx;
   - posprocesa con python-docx: Times New Roman con los tamaños del PDF; título y autores en una columna y el resto en dos; secciones continuas de una columna para tablas y figuras anchas; títulos numerados (I, A, 1); "Resumen—" y "Palabras clave—"; leyendas "Tabla I" arriba y "Fig. 1." abajo; tablas con filetes superior, inferior y bajo el encabezado y anchos de columna tomados de la especificación LaTeX; encabezado con título corto y número de página; referencias con sangría francesa;
   - comprueba que el docx tiene todas las tablas y figuras, conviértelo a PDF y mira las páginas.
6. Cuenta palabras como Word (resumen, cuerpo, tablas, referencias) y avisa si hay límites.

### Fase 12. Verificación de referencias

1. Extrae, para cada referencia de contexto o de método, las frases del manuscrito que la citan.
2. Lanza verificadores en paralelo (plantilla 8.9), con 8–15 referencias por agente.
3. Para cada referencia: texto completo leído (sí/no y URL), veredicto por afirmación (respaldada, parcial, no respaldada, no leída), evidencia breve y redacción propuesta.
4. Aplica: quita las no leídas (y la afirmación que dependía de ellas, o reescríbela con una fuente leída); corrige las parciales; sustituye por fuentes leídas cuando haga falta (verifica su DOI en Crossref).
5. Los estudios incluidos que se citen deben tener texto completo verificado; los descritos solo por título (p. ej., "los más citados") no se citan.
6. Guarda `verificacion_referencias.md` con la fuente y el veredicto de cada una.

### Fase 13. Material suplementario y paquete

1. Excel con openpyxl (una hoja por tema, encabezados claros, anchos, paneles fijos, diccionario de datos automático):
   - índice; cronología; lista PRISMA 2020 con la **página calculada desde el PDF** por anclas de texto; búsquedas (PRISMA-S); flujo con fórmulas; cribado completo con citas; exclusiones por motivo; concordancia con tablas de contingencia y κ en fórmulas; auditoría; conjuntos de referencia (diseño e independiente); mapa; extracción; evidencia por dimensiones; citas con página; calidad con fórmulas; efectos por grupo; comunidades con etiqueta y justificación; documentos por comunidad; representativos; desviaciones; robustez (salida depurada, sin trazas de error); series anuales; diccionario de datos.
   - Recalcula con LibreOffice y exige cero errores de fórmula.
2. Protocolo: versión original y versión con anexo de enmiendas (docx y pdf).
3. **Libro de verificación humana** (Excel):
   - V1: muestra ciega estratificada del cribado (consensos excluidos, consensos incluidos, adjudicados incluidos con confianza baja y alta, adjudicados excluidos); columnas para dos revisores y consenso; clave en hoja aparte; fórmulas por estrato y estimaciones ponderadas de sensibilidad, especificidad y VPP.
   - V2: afirmaciones clave del nivel 2 con cita y página; columnas "correcto sí/no/parcial" y valor corregido.
   - V3: muestra proporcional de no seleccionados para el nivel 2; columnas por dimensión y fórmula de falsos negativos estimados.
4. Informe de debilidades (qué requiere trabajo humano, qué se corrigió, qué falta de los autores) y, si hubo observaciones de revisores, respuesta punto por punto con la ubicación de cada cambio (md y docx).
5. Zip: manuscrito (pdf, docx, Turnitin, LaTeX compilable con figuras y clase), protocolo, suplementario, prompts y reglas, scripts, datos, verificación humana, respuesta, informe y un LEEME con el contenido y el recuento de palabras.
6. Copia a la carpeta del usuario si está conectada (sin borrar nada suyo) y envía los archivos principales.

### Fase 14. Revisión final

1. **Revisor crítico independiente:** dale el manuscrito, las tablas y los datos, no tus conclusiones. Pídele errores numéricos, incoherencias entre secciones, sobreinterpretaciones, afirmaciones sin respaldo y omisiones PRISMA.
2. Corrige en este orden: definiciones, verificación, recálculo, tablas y etiquetas, y al final resumen, discusión y conclusiones.
3. **Humanizador** sobre la prosa, sin tocar cifras, citas, tablas ni comandos. Después, un script compara los números y las claves de cita antes y después: deben ser idénticos.
4. Recompila todo, regenera el Excel (las páginas PRISMA cambian), rehace el zip y vuelve a entregar.

---

## 7. Lista de comprobación antes de cada entrega

- [ ] Los números del resumen, el texto, las tablas y las figuras coinciden con los JSON/CSV.
- [ ] El flujo PRISMA cuadra (identificados − retirados − duplicados = cribados; cribados − excluidos = incluidos).
- [ ] Cada cita del manuscrito tiene texto completo leído y registro de verificación.
- [ ] Autores, ORCID, correos y afiliaciones son los que dio el usuario; ninguno deducido.
- [ ] Financiamiento, conflictos y uso de IA declarados según el usuario.
- [ ] Conclusiones limitadas al corpus recuperado; exclusiones de diseño y cobertura medida declaradas.
- [ ] PRISMA y SWiM presentados como guías de reporte; desviaciones numeradas y enmiendas en el protocolo.
- [ ] El PDF compila sin cajas desbordadas relevantes; el Word tiene todas las tablas y figuras y el mismo formato.
- [ ] El resumen respeta el límite contado como Word.
- [ ] El Excel tiene cero errores de fórmula y ninguna traza de error; la lista PRISMA tiene página para cada ítem.
- [ ] El zip contiene todo y el LEEME está actualizado.
- [ ] Archivos copiados a la carpeta del usuario y enviados.

---

## 8. Plantillas de prompt

Reemplaza `<…>`. Todas siguen la plantilla general de la sección 5 (rol, sin internet, temporales propios, validación con Python, respuesta de una línea).

### 8.1 Cribador A
```
Eres el CRIBADOR A. Lee <criterios_cribado.md> completo. Lee <lotes_A/lote_NN.json> (id, title, abstract, year, source, doctype).
Para CADA registro lee título y resumen completos y decide en este orden: primero comprueba I1…In; si los cumple, INCLUIR; si falla alguno, el PRIMER código E que aplique; si no puedes decidir, DUDOSO.
Salida <res_A/lote_NN.jsonl>: {"id","decision","codigo","cita","nota"}; decision ∈ INCLUIR|EXCLUIR|DUDOSO; codigo = I, D o E1…En; cita = fragmento LITERAL de 5–30 palabras del título o el resumen; nota ≤15 palabras.
Verifica una línea por id y que cada cita sea subcadena exacta de title + " " + abstract.
Responde: "lote NN: n=…, INCLUIR=…, EXCLUIR=…, DUDOSO=…".
```

### 8.2 Cribador B
Igual que A, con lotes en orden aleatorio y este orden de evaluación: "primero busca el PRIMER código de exclusión que aplique; si ninguno aplica, comprueba I1…In; si los cumple, INCLUIR; si no puedes decidir, DUDOSO".

### 8.3 Tercer revisor del cribado
```
Eres el TERCER REVISOR. Lee <criterios_cribado.md> completo. Lee <adjudicacion/lotes/adj_NN.json>: cada registro trae título, resumen, las decisiones de A y B con código y nota, y "tipo" (discrepancia, incluir_dudoso, ambos_dudoso).
Decide de forma independiente; las notas de A y B orientan, no son votos. Decisión binaria: INCLUIR si el resumen muestra o hace razonablemente probable que se cumplen I1…In; EXCLUIR con el PRIMER código que aplique. Si no se puede saber, elige lo más probable con confianza "baja". Sin resumen: juzga por título, fuente y tipo; si no hay forma de saberlo, EXCLUIR con confianza baja y nota "sin resumen".
Salida <adjudicacion/res/adj_NN.jsonl>: {"id","decision","codigo","confianza","cita","nota"}; confianza ∈ alta|baja.
Responde: "adj NN: n=…, INCLUIR=…, EXCLUIR=…, baja=…".
```

### 8.4 Auditor
Igual que 8.3, pero el lote solo trae título, resumen, año, fuente y tipo (sin decisiones previas) y el rol es "REVISOR DE AUDITORÍA: revisas a ciegas una muestra ya cribada; no conoces las decisiones".

### 8.5 Codificador del mapa (C1 / C2)
```
Eres el CODIFICADOR <C1|C2> del mapa. Lee <libro_codigos.md> completo. Lee <lotes_C*/map_NN.json> (id, title, abstract, year, source).
Codifica CADA registro con los códigos del libro, escritos exactamente igual. No inventes: usa "no_reporta" o "no".
Salida <res_C*/map_NN.jsonl> con las claves exactas {"id", <campos del libro>, "cita_metodo", "cita_evidencia", "nota"}. Listas como listas JSON.
Verifica: una línea por id; códigos dentro de las listas del libro (cópialas en un diccionario de validación); familia_principal ∈ familias; citas como subcadena exacta.
Responde: "map <C*> NN: n=…, <conteos por ámbito>, nivel2=…".
```

### 8.6 Extractor de evidencia
```
Eres el EXTRACTOR de evidencia. Lee <formulario_evidencia.md> completo (dimensiones y reglas R1–R7).
Lee <evidencia/lotes/ev_NN.json> (lista de ids). Para cada id lee el texto completo <txt/<id>.txt> (Métodos, Resultados, Validación, Discusión).
Registra cada dimensión por separado con {valor, cita, nota}; cita = fragmento LITERAL de 5–40 palabras del texto completo. No infieras lo que el texto no dice.
Salida: un JSON por estudio <evidencia/res/<id>.json> con las claves del formulario.
Verifica que cada cita con valor "si" sea subcadena del texto (normalizando espacios y guiones de corte).
Responde: "ev NN: n=…, criterio=…, generalizacion=…, efecto_observado=…".
```

### 8.7 Adjudicador de evidencia
```
Eres el TERCER REVISOR de la extracción. Lee <formulario_evidencia.md> completo.
Para cada id de <evidencia/lotes/ver_N.json>: lee el texto completo y la extracción <evidencia/res/<id>.json>.
Decide el valor FINAL de cada dimensión aplicando las reglas R1–R7, que prevalecen sobre el criterio del extractor (copia aquí las reglas completas).
Salida <evidencia/verif/<id>.json>: la extracción final completa más "cambios" (lista de {campo, antes, despues}) y "justificacion" (≤40 palabras).
Responde: "ver N: n=…, con_cambios=…".
```

### 8.8 Juez de elegibilidad (conjunto independiente)
```
Juzgas la ELEGIBILIDAD de candidatos para un conjunto de referencia independiente. Lee <criterios_cribado.md> completo. Lee <candidatos_N.json> (doi, year, title, venue, abstract).
Decide ELEGIBLE (cumple I1…In), NO (con el primer código E) o INCIERTO. Sé conservador: ELEGIBLE solo si título y resumen lo muestran claramente.
Salida <eleg_N.jsonl>: {"doi","decision","codigo","nota"}.
Responde: "ELEG N: n=…, ELEGIBLE=…, NO=…, INCIERTO=…".
```

### 8.9 Verificador de referencias
```
Para cada referencia de <claims.md> (clave, referencia completa y frases del manuscrito que la citan):
1. Obtén el TEXTO COMPLETO solo de fuentes legítimas: Unpaywall (api.unpaywall.org/v2/<DOI>?email=<correo>), PubMed Central, Europe PMC, arXiv, repositorio institucional, editor en acceso abierto, paper-search-mcp si está disponible. Nunca sitios piratas. Máximo ~6 intentos por referencia.
2. "Texto completo leído" solo si accediste al cuerpo, no solo al resumen.
3. Veredicto por afirmación: RESPALDADA, PARCIAL (qué corregir), NO RESPALDADA o NO LEÍDO.
4. Si es parcial o falsa, propone una redacción fiel al texto.
Devuelve una tabla: clave | leído (sí/no) | URL | veredicto | evidencia (paráfrasis y como máximo una cita de menos de 15 palabras con sección) | redacción propuesta.
```

---

## 9. Scripts que hay que escribir

| Script | Hace |
|---|---|
| `merge_dedupe.py` | normaliza exportaciones, filtra por tipo, deduplica en tres pasadas, asigna ids |
| `make_batches.py` | arma lotes A (orden fijo) y B (aleatorio con semilla), de adjudicación y de auditoría |
| `screen_check.py` | valida salidas de agentes (ids, códigos, citas) |
| `consolidar_cribado.py` | une A, B y tercer revisor; calcula κ, acuerdo y auditoría; aplica retractados; escribe `decision_final.json` |
| `retracciones.py` | consulta Crossref y Retraction Watch por DOI |
| `mapa_check.py` / `ext_kappa.py` | valida la codificación y calcula κ por campo |
| `ft_validate.py` | convierte y verifica textos completos |
| `evidencia.py` | consolida extracción y adjudicación, aplica R4, calcula indicadores, tablas por familia y de efectos |
| `citas_evidencia.py` | comprueba citas y busca su página en el PDF |
| `analisis.py` | indicadores del mapa, IC de Wilson, serie anual, modelos logísticos, sensibilidad, bibliometría, Louvain con estabilidad, figuras (semilla fija y `PYTHONHASHSEED`) |
| `fig_prisma.py` | diagrama de flujo con los números del JSON |
| `refs.py` | formatea referencias desde Crossref con correcciones manuales |
| `build_manuscrito.py` | arma la bibliografía por orden de cita, compila el PDF y el PDF sin referencias, llama a `build_word.py` |
| `build_word.py` | Word con el formato del PDF (fase 11) |
| `build_suplementario.py` | Excel con todas las hojas, páginas PRISMA desde el PDF, diccionario |
| `build_verificacion_humana.py` | libro V1–V3 con fórmulas |

Todos leen y escriben en las carpetas de la sección 4 y son deterministas.

---

## 10. Errores que ya ocurrieron y cómo evitarlos

| Error | Prevención |
|---|---|
| El lector de métricas tomó "F1" como 1,0 o el "95 %" del IC como valor | métrica principal extraída por el agente con la regla R7, no por expresión regular |
| Las comunidades cambiaban al quitar dos nodos | Louvain con 100 semillas y estabilidad informada |
| Un κ mal copiado al texto | tablas generadas desde los datos y texto cotejado con los JSON |
| Una variable única de "confirmado" mezclaba tipos de evidencia | extracción por dimensiones desde el inicio |
| Reevaluación con la misma matriz contada como efecto | regla R4 |
| Ámbito decidido por la empresa y no por la actividad | regla R6 |
| Estudios descritos por su título citados como leídos | fase 12 y principio 2 |
| Correos de coautores deducidos por patrón | principio 1 |
| Conjunto de referencia usado para ajustar y para medir | añadir un conjunto independiente |
| "Publicación más rápida que la evidencia" sin datos | serie anual con regresión |
| "Emergente o en declive" leído de un mapa estático | cuadrante "periférico" |
| Estabilidad alta tomada como etiqueta correcta | etiquetas justificadas con representativos |
| Word sin tablas anchas ni referencias cruzadas | preprocesar el LaTeX y contar las tablas del docx |
| Traza de error de Python dentro del Excel | depurar las salidas de texto antes de volcarlas |
| Retractados entre los incluidos | consulta de retracciones antes de analizar |

---

## 11. Comunicación con el usuario

- Al empezar, una frase con lo que vas a hacer y una lista de tareas por fase.
- Avisa de inmediato cuando algo cambia el resultado (cobertura baja, retractados, error en una cifra ya entregada) y di qué corregiste.
- Entrega borradores en cuanto sean útiles.
- Al final: qué cambió, qué queda para personas (verificación humana, textos faltantes, declaración de IA, CRediT) y dónde están los archivos, sin recapitular cada paso.