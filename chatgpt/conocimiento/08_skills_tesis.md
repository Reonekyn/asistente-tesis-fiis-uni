# Skills del kit de tesis



## ── Archivo: skills/tesis-uni-asistente/SKILL.md ──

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


## ── Archivo: skills/tesis-uni-matriz-consistencia/SKILL.md ──

# Matriz de consistencia y operacionalización

## Construir
1. Extrae del documento: título, problema general y específicos, objetivo general y específicos, hipótesis general y
   específicas, VI, VD, dimensiones, indicadores, diseño, población, muestra, técnicas, instrumentos y pruebas.
2. Llena `plantillas/matriz_consistencia.md` (una fila por nivel: general, específico 1, 2, …) y
   `plantillas/operacionalizacion.md`.
3. Si falta algún elemento, déjalo como `[FALTA]` y no lo inventes.

## Auditar (cada punto que falle es una observación de FONDO)
| Regla | Cómo se comprueba |
|---|---|
| Correspondencia 1 a 1 | N.º de problemas específicos = objetivos específicos = hipótesis específicas = dimensiones de la VD (o justificado) |
| Mismas variables | VI y VD con las mismas palabras en título, problema, objetivo, hipótesis, matriz y conclusiones |
| Verbos | Objetivos en infinitivo que miden un efecto («determinar», «evaluar en qué medida»), no actividades («implementar») |
| Hipótesis contrastables | Afirmación con dirección (mejora, reduce, incrementa) sobre un indicador medible |
| Indicadores | Cada dimensión con al menos un indicador con fórmula, unidad, fuente y periodo |
| Diseño ↔ hipótesis | Si la hipótesis afirma un efecto, el diseño mide antes/después o compara grupos |
| Prueba ↔ escala y emparejamiento | Razón/intervalo: mismas unidades antes y después → t pareada o Wilcoxon; unidades distintas (p. ej. pedidos de cada periodo) → t de Welch o Mann-Whitney. Ordinal → Wilcoxon o Mann-Whitney. Proporciones independientes → z de dos proporciones o chi-cuadrado 2×2; McNemar solo con las mismas unidades |
| Conclusiones | Una por objetivo, en el mismo orden |

## Salida
La matriz reconstruida + lista de rupturas con la corrección propuesta (texto alternativo para cada celda problemática).


## ── Archivo: skills/tesis-uni-antecedentes/SKILL.md ──

# Antecedentes para tesis UNI

## Herramientas (Python 3, sin instalar nada)
| Fuente | Comando |
|---|---|
| Repositorio UNI (tesis UNI) | `python3 herramientas/repositorio_uni.py buscar "<términos>" --desde 2018 --programa "Ingeniería Industrial" --csv tesis/fuentes/uni.csv` |
| Ficha de una tesis UNI | `python3 herramientas/repositorio_uni.py ficha 20.500.14076/<número>` |
| Descargar PDF abierto | `python3 herramientas/repositorio_uni.py descargar 20.500.14076/<número> --carpeta tesis/fuentes` |
| Trabajos de un asesor | `python3 herramientas/repositorio_uni.py asesor "Valdivia Camacho, Gloria Esther"` |
| Tesis de todo el Perú (ALICIA) | `python3 herramientas/alicia.py "<términos>" --limite 50 --csv tesis/fuentes/alicia.csv` |
| Papers internacionales | skill `skills/buscar-papers-ingenieria/SKILL.md`, o el MCP `paper-search` (ver README) |
| Inventario FIIS Industrial 2015-2025 | `datos/inventario_industrial_2015-2025/inventario.csv` (asesor, tema, sector, línea inferida) |

Las tesis UNI con candado (acceso restringido) **no se pueden descargar**: solo se consultan en físico en la Biblioteca
Central. Puedes citarlas usando su ficha (título, resumen, año), pero marca «solo resumen».

## Procedimiento
1. Términos en español e inglés por eje: VI + VD; VI + sector; VD + sector; método. Usa sinónimos (p. ej. «Lean
   Manufacturing», «manufactura esbelta», «5S», «Kaizen»).
2. Ejecuta las búsquedas y guarda CSV en `tesis/fuentes/`; registra cada búsqueda en `tesis/fuentes/log_busquedas.md`.
3. Criba por título y resumen; prioriza últimos 5-7 años, similitud de VI y VD, y sector.
4. Llena `plantillas/ficha_antecedente.md` por cada antecedente elegido (objetivo, método, muestra, resultado con cifras, relación).
5. Verifica con `skills/verificar-citas/SKILL.md`.
6. Entrega al agente `agentes/04-antecedentes.md` para la redacción.

## Reglas
Nada de memoria: si un antecedente no sale de una búsqueda de esta sesión, no existe. No copies resúmenes: Turnitin
compara contra los repositorios.


## ── Archivo: skills/tesis-uni-formato/SKILL.md ──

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
