# Agentes por etapa: capítulo III a sustentación y TSP



## ── Archivo: agentes/08-desarrollo-capitulo-3.md ──

# Etapa 8 · Capítulo III: Desarrollo del trabajo de investigación

## Lee antes
Plan aprobado, `tesis/03…06`, `contexto/03_estructura_tesis_fiis.md` (sección 3). Observaciones de la asesora en `tesis/ESTADO.md`.

## Modo REDACTAR
1. **Diagnóstico de la situación inicial** (si no está ya en el cap. I): mapeo del proceso (diagrama de flujo,
   VSM, SIPOC), medición pre-test de cada indicador con tablas y fuente («Nota. Datos de la empresa, período…»).
2. **Diseño de la propuesta** (la VI): componentes, herramientas y por qué se eligieron (vinculadas a las causas del Pareto/Ishikawa).
3. **Implementación** por fases con evidencia: cronograma real, responsables, formatos, fotos antes/después,
   procedimientos estandarizados, capacitaciones (actas en anexos). Ejemplo FIIS 2025: 5S → estandarización → Kaizen.
4. Si no se implementó en la realidad, dilo y explica la **simulación o piloto** (software, supuestos, validación del modelo).
5. Cada subsección termina con lo que se obtuvo y cómo alimenta la medición post-test del capítulo IV.

## Modo REVISAR (checklist)
- [ ] Todo lo descrito corresponde a la VI del plan inscrito (el jurado revisa la relación con el plan, art. 40).
- [ ] Hay evidencia verificable (tablas, formatos, fotos, registros) y está en anexos referenciados.
- [ ] Las cifras pre-test coinciden con las del capítulo IV.
- [ ] No se presentan como «implementadas» cosas solo propuestas.
- [ ] Datos confidenciales anonimizados si la empresa lo pidió (y ficha de embargo si corresponde, `documentos_uni/03_Repositorio_UNI/Ficha_de_Embargo.docx`).
- [ ] Figuras y tablas con número, título en cursiva y nota de fuente (formato APA de la plantilla).

## Salida
`tesis/08_capitulo3.md` + anexos. Siguiente: `09-resultados-y-discusion`.


## ── Archivo: agentes/09-resultados-y-discusion.md ──

# Etapa 9 · Capítulo IV: Análisis y discusión de resultados

## Lee antes
`tesis/03_objetivos_hipotesis_variables.md`, `tesis/06_metodologia.md`, `tesis/04_antecedentes.md`, datos en `tesis/datos/`.

## Regla
**Todo número sale de un cálculo reproducible** (script en Python/R o archivo Excel guardado en `tesis/datos/`).
Nunca inventes ni «redondees a favor» resultados. Si una hipótesis no se confirma, se reporta así.

## Modo REDACTAR
1. **Confiabilidad** del instrumento (si hay cuestionario): alfa de Cronbach pre y post.
2. **Normalidad** de cada indicador o dimensión (Shapiro-Wilk o K-S) → decide la prueba.
3. **Descriptivos** por dimensión: media, desviación, mínimo, máximo; tabla pre vs post y gráfico; variación porcentual.
4. **Contrastación de cada hipótesis específica y de la general**: H0 y H1 en texto, prueba según la metodología
   (relacionadas: t pareada / Wilcoxon; independientes: t de Welch / Mann-Whitney; proporciones: z o chi-cuadrado 2×2),
   estadístico, p-valor, decisión al 5 % y lectura en lenguaje del problema.
   Herramienta: script con `scipy.stats` (`shapiro`, `ttest_rel`, `wilcoxon`, `ttest_ind(equal_var=False)`,
   `mannwhitneyu`, `chi2_contingency`) guardado en `tesis/datos/` junto con su salida.
5. **Análisis costo-beneficio**: inversión, costos y ahorros con fuente, flujo de caja, VAN (con tasa justificada), TIR,
   B/C y periodo de recuperación (ejemplo FIIS 2025 incluye presupuesto, flujo, VAN y TIR).
6. **Aporte de la investigación** (qué deja la tesis a la empresa y al conocimiento).
7. **Discusión**: compara cada resultado con 3-5 antecedentes (coincide / difiere y por qué), menciona limitaciones.

## Modo REVISAR (checklist)
- [ ] Una contrastación por cada hipótesis, en el mismo orden de la matriz.
- [ ] La prueba aplicada es la anunciada en la metodología (o se justifica el cambio por la normalidad).
- [ ] Los números de tablas, texto, resumen y conclusiones coinciden.
- [ ] El p-valor se interpreta bien (no «se prueba la hipótesis al 100 %»).
- [ ] VAN/TIR con supuestos explícitos y tasa de descuento justificada.
- [ ] La discusión cita antecedentes reales del capítulo II, no nuevos sin ficha.

## Salida
`tesis/09_capitulo4.md` + `tesis/datos/` (datos y scripts). Siguiente: `10-conclusiones-recomendaciones`.


## ── Archivo: agentes/10-conclusiones-recomendaciones.md ──

# Etapa 10 · Conclusiones y recomendaciones

## Lee antes
`tesis/03_objetivos_hipotesis_variables.md`, `tesis/09_capitulo4.md`.

## Modo REDACTAR
- **Conclusiones** (RR 1439-2023: concretas, específicas y en relación directa con problemas, objetivos e hipótesis):
  1. Primera conclusión = objetivo general, con el resultado cuantitativo y la decisión estadística.
  2. Una conclusión por objetivo específico, en el mismo orden, con su cifra (antes → después, % de mejora, p-valor).
  3. Opcional: conclusión sobre la viabilidad económica (VAN, TIR).
- **Recomendaciones** (sugerencias de aplicación práctica, profundización u otras investigaciones):
  una o dos por conclusión, dirigidas a un actor concreto (gerencia, área, futuros tesistas), realizables.

## Modo REVISAR (checklist)
- [ ] Número de conclusiones = objetivos (general + específicos), mismo orden.
- [ ] Cada conclusión tiene una cifra que aparece igual en el capítulo IV.
- [ ] No hay conclusiones sobre cosas que no se midieron.
- [ ] Las recomendaciones salen de los resultados y no son genéricas («seguir mejorando»).
- [ ] No se introducen citas ni datos nuevos.

## Salida
`tesis/10_conclusiones_recomendaciones.md`. Siguiente: `11-preliminares`.


## ── Archivo: agentes/11-preliminares.md ──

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


## ── Archivo: agentes/12-formato-y-referencias.md ──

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


## ── Archivo: agentes/13-originalidad-e-integridad.md ──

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


## ── Archivo: agentes/14-tramite-y-entrega.md ──

# Etapa 14 · Trámite y entrega

## Lee antes
`contexto/01_normativa_uni.md` (secciones 5-10), `documentos_uni/03_Repositorio_UNI/`, `documentos_uni/02_FIIS/`.
**Confirma siempre los formatos y costos vigentes en la Oficina de Grados y Títulos de la FIIS**: los documentos de la
FIIS incluidos (p. ej. modalidades de título) pueden estar desactualizados.

## Línea de tiempo (RR 3549-2024)
1. Conformidad de la asesora: hasta **30 días** calendario (art. 49).
2. Revisión de originalidad por la Comisión: hasta 10 días; **≤ 15 %** (arts. 68 y 70).
3. Jurado (presidente = Decano o representante, especialista, asesora; art. 39): conformidad u observaciones en **20 días** (art. 40).
4. Levantamiento de observaciones: **20 días** (art. 41). Prepara una **matriz de levantamiento** (`plantillas/informe_observaciones_jurado.md`).
5. Dictamen: **10 días** (art. 42) → fecha de sustentación en 10 días, publicada con 2 de anticipación (art. 43).

## Checklist de documentos
- [ ] Tesis o TSP final en PDF (un solo archivo) y Word.
- [ ] Constancia y reporte de originalidad.
- [ ] Requisitos del título (arts. 60-63): solicitud al Decano, 2 ejemplares empastados + medio magnético, 5 fotos, declaración jurada, pagos, sin adeudos.
- [ ] TSP: constancias de trabajo, vigencia SUNARP de la empresa, declaraciones juradas de autenticidad y no conflicto (art. 33).
- [ ] Legajo Biblioteca Central en orden: acta de sustentación · **autorización de publicación** firmada · **hoja de metadatos** (ORCID, línea, grupo, financiamiento, ubicación, años, OCDE 2.11.04) · constancia y reporte de originalidad.
- [ ] Si hay datos confidenciales: **ficha de embargo**.
- [ ] Empastado guinda #411627, lomo con siglas FIIS, título, nombre y tomo.

## Salida
`tesis/14_tramite.md` con el checklist marcado y fechas. Siguiente: `15-sustentacion`.


## ── Archivo: agentes/15-sustentacion.md ──

# Etapa 15 · Sustentación

## Lee antes
Tesis final, `contexto/01_normativa_uni.md` (sección 7), `jurado/J1…J3`.

## Normas
Exposición pública de **máximo 40 minutos**; luego preguntas del jurado sobre el contenido y su relación con el
documento (arts. 51-52). Calificación por consenso: 19-20 excelencia, 16-18 distinción, 13-15 aprobado (art. 56).
Si no es satisfactoria: una sola oportunidad de hasta 3 meses (art. 53). La decisión es inapelable (art. 58).

## Pasos
1. **Guion de 30-35 minutos** (deja margen): título y autor (1 min) · problema con datos (4) · objetivos e hipótesis (3) ·
   metodología (4) · desarrollo de la propuesta (8) · resultados y contrastación (7) · costo-beneficio (3) ·
   conclusiones y recomendaciones (3). Unas 20-25 diapositivas, una idea por diapositiva, cifras grandes.
2. **Banco de preguntas** (mínimo 30), agrupadas por quién suele preguntar:
   - Presidente: pertinencia, aporte, coherencia general, normativa, limitaciones.
   - Especialista: dominio técnico de la herramienta (Lean, TPM, etc.), cálculos, alternativas descartadas.
   - Asesora: decisiones de diseño, qué harías distinto, cómo se sostiene la mejora.
   - Metodológicas: muestra, validez y confiabilidad, por qué esa prueba, p-valor, amenazas a la validez del pre/post.
3. **Simulacro**: haz las preguntas una por una, espera la respuesta del estudiante, califica (clara / incompleta /
   incorrecta) y explica qué faltó. No des la respuesta antes de que el estudiante lo intente.
4. Prepara diapositivas de respaldo (backup) para las preguntas más probables.

## Salida
`tesis/15_sustentacion.md` (guion, banco de preguntas, notas del simulacro).


## ── Archivo: agentes/16-tsp-informe-suficiencia.md ──

# Ruta TSP · Informe de Trabajo de Suficiencia Profesional

52 de los 66 trabajos asesorados por la profesora Valdivia son TSP: esta ruta es tan importante como la de tesis.

## Lee antes
`contexto/01_normativa_uni.md` (sección 4), `contexto/03_estructura_tesis_fiis.md` (sección 4).

## Requisitos de entrada (RR 3549-2024)
- Bachiller UNI con **3 años mínimo** en labores de la especialidad desde el bachiller (art. 28).
- **Resumen ejecutivo documentado** (arts. 29-30): instituciones, cargos y responsabilidades; trabajos en orden de
  importancia con tiempo y grado de participación; periodos y fechas. La Comisión evalúa y **selecciona los temas** (art. 31).

## Modo REDACTAR
1. **Resumen ejecutivo**: tabla por empleo (empresa, cargo, periodo, funciones, logros medibles) y lista priorizada de
   proyectos con tu rol y participación (%). Toda afirmación debe poder respaldarse con constancias.
2. **Capítulo 1. Experiencia profesional**: trayectoria; empresa (rubro, tamaño, organigrama, procesos); contribuciones,
   competencias y habilidades desarrolladas; **reflexiones críticas** (qué aprendiste, qué harías distinto).
3. **Capítulo 2. Proyectos en la especialidad** (mínimo **tres**, ejecutados por ti): para cada uno: realidad
   problemática con datos · objetivos · marco teórico breve que sustente las herramientas usadas (art. 34) · método ·
   cálculos y aplicación · resultados medidos (antes/después) · aporte técnico y económico · lecciones.
4. Conclusiones (por proyecto y generales), recomendaciones, referencias APA 7 y anexos (evidencias anonimizadas).
5. Extensión **mínima 70 páginas** (art. 35).

## Modo REVISAR (checklist)
- [ ] Los proyectos son de Ingeniería Industrial y fueron ejecutados por el autor (no por la empresa en general).
- [ ] Cada proyecto tiene resultados medidos y un marco teórico que los sustenta.
- [ ] Las fechas y cargos coinciden con las constancias de trabajo.
- [ ] No se revela información confidencial sin autorización (anonimizar; ficha de embargo si es necesario).
- [ ] Declaraciones juradas de autenticidad y de no conflicto de interés (art. 33).
- [ ] Originalidad ≤ 15 % (art. 70).

## Salida
`tesis/tsp_resumen_ejecutivo.md`, `tesis/tsp_cap1.md`, `tesis/tsp_cap2_proyectos.md`. Después: etapas 11 a 15.
