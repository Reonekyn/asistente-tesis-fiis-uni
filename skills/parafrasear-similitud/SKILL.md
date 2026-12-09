---
name: "parafrasear-similitud"
description: "Parafrasea textos académicos en español para bajar la similitud de Turnitin sin perder sentido, citas ni términos técnicos, y mide las coincidencias que quedan."
---

# Parafrasear para bajar la similitud (español académico)

Esta skill reescribe textos académicos en español para que dejen de coincidir palabra por palabra con sus fuentes, que es lo que marca Turnitin, sin tocar el sentido, las citas, los datos ni los términos técnicos. Reúne cinco cosas:

1. **Síntesis de párrafo completo**: se extraen las ideas y se redacta de nuevo, en lugar de cambiar sinónimos oración por oración.
2. **Protección previa** de lo que no se toca: citas, cifras, términos, nombres, normas y citas textuales.
3. **Técnicas propias del español**: orden flexible de la oración, nominalización, pasiva refleja, subordinación, cambio de perspectiva.
4. **Medición objetiva** con un script (`similitud.py`, sección 15) que dice qué tramos siguen iguales.
5. **Control de calidad**: fidelidad al original, norma del español y registro académico, sin muletillas ni rastros de texto generado por IA.

Úsala cuando pidan bajar la similitud o el porcentaje de Turnitin, parafrasear, «decirlo con otras palabras», reformular, quitar coincidencias o mejorar la originalidad de un marco teórico, antecedentes, metodología, informe, monografía, artículo o tesis.

---

## 1. Reglas fijas

**Lo que se cambia es la expresión, nunca el contenido ni la autoría.** Parafrasear con palabras propias y citar la fuente es lo que piden APA y cualquier reglamento académico. Casi siempre, una similitud alta viene de material legítimo mal resuelto: definiciones copiadas aunque tengan cita, antecedentes calcados del resumen de otra tesis, metodología «de cajón» que se repite en miles de trabajos. Eso es lo que esta skill arregla.

**Nunca, aunque se pida:**
- Quitar una cita, moverla a otra idea o inventar una referencia.
- Inventar datos, cifras, ejemplos, nombres o detalles «para que suene más propio».
- Cambiar un término técnico por un sinónimo («matriz IPERC» no pasa a ser «tabla de riesgos»).
- Usar trucos contra el detector: caracteres invisibles, letras de otro alfabeto que se ven iguales, texto convertido en imagen, espacios raros, cadenas de sinónimos sin sentido o herramientas «humanizadoras». Son falta académica y no funcionan: Turnitin marca los caracteres reemplazados y el texto oculto, y su detector de IA identifica los humanizadores (sección 11).
- Traducir un artículo en inglés y presentarlo como redacción propia. Usar una fuente en inglés es válido si se cita y se reelabora la idea, pero una traducción literal puede coincidir igual: Turnitin tiene una función opcional que traduce al inglés los textos en español para compararlos.
- Presentar texto ajeno como propio. Si un fragmento claramente viene de una fuente y no tiene cita, se parafrasea igual, pero se marca `[CITA PENDIENTE: ¿fuente?]` y al final se pide la fuente.

Si el usuario pide algo de esta lista, explica en una frase por qué no y ofrece la alternativa honesta: cita textual, paráfrasis con cita o síntesis de varias fuentes.

**Solo se toca lo que hace falta.** Si hay reporte, se reescribe lo que está marcado. Si no lo hay, se reescriben las zonas de riesgo (sección 3, paso 2). Reescribir todo un documento desperdicia tiempo y abre la puerta a errores de sentido.

**El registro siempre es académico.** Bajar la similitud no es volver el texto coloquial ni «humanizarlo» con frases sueltas. Un texto que pasa Turnitin pero ya no parece académico no sirve.

**Se mide, no se supone.** Cada fragmento reescrito se compara con su original usando el script antes de entregarlo.

---

## 2. Antes de empezar

**Lo que se necesita:** el texto, pegado o en archivo (.docx, .pdf, .txt, .md).

**Lo que ayuda, si lo hay:**
- El reporte de Turnitin (PDF o capturas) o el texto de las fuentes con las que coincide.
- Otros párrafos escritos por el propio usuario, para imitar su voz: largo de oración, conectores, persona gramatical.
- El estilo de citas, si no es APA.

**Lo que se decide sin preguntar:**
- Estilo de citas: el que ya usa el texto; si no se nota, APA 7.
- Variedad del español: la del texto. Por defecto, español de Perú y Latinoamérica: «computadora», «celular», ustedes; nada de «ordenador», «móvil» ni vosotros.
- Persona y tiempo verbal: los del texto. Un proyecto de tesis va en futuro («se aplicará»), un informe final en pasado («se aplicó»), el marco teórico en presente.
- Intensidad de la reescritura: según cuánto coincide (paso 4).
- Modo de trabajo: directo, salvo que corresponda el guiado (ver abajo).

**Modos de trabajo:**
- **Directo** (por defecto): Claude reescribe, mide y entrega el texto.
- **Guiado**: Claude no redacta el párrafo final. Por cada fragmento entrega:
  1. los tramos que coinciden;
  2. las ideas núcleo en notas;
  3. dos o tres sugerencias concretas de estructura (por dónde empezar, qué técnica de la sección 4 aplicar a cada oración, qué términos mantener).

  El usuario redacta y Claude mide su texto, le muestra los tramos que quedan y corrige norma y fidelidad.

  Usa el modo guiado cuando el usuario quiera redactar él mismo o aprender a parafrasear, o cuando le preocupe el indicador de IA de Turnitin. Úsalo también, en lugar del directo, si el curso o el reglamento prohíbe redactar con IA.

**Cuándo preguntar:** solo si falta algo imprescindible, y en un único mensaje. Por ejemplo, si llega un documento de 60 páginas sin reporte, pregunta qué capítulos están marcados o pide el reporte; mientras tanto, empieza por las zonas de riesgo. Si nadie responde, sigue con la lectura más razonable y dilo al entregar.

---

## 3. Flujo de trabajo

### Paso 1. Preparar los archivos

1. Guarda el texto original del usuario en `original.txt`. Si es .docx, extrae los párrafos con python-docx o pandoc. Si es PDF, extrae el texto; si no sale, usa la skill de lectura de PDF.
2. Si hay texto de las fuentes, guárdalo en `fuente1.txt`, `fuente2.txt`, etc.
3. Crea `terminos.txt` con los términos protegidos, uno por línea (paso 3).
4. Si `similitud.py` no existe en el directorio de trabajo, créalo copiando **exactamente** el bloque de la sección 15. Usa solo la biblioteca estándar de Python 3. El script lee directamente archivos .docx, así que no hace falta convertirlos para medir.

### Paso 2. Diagnóstico: dónde está la coincidencia

**Con reporte de Turnitin:**
- La lista de fuentes muestra el porcentaje de cada una. Trabaja de la fuente con más porcentaje hacia abajo: unas pocas fuentes suelen concentrar la mayor parte.
- En el PDF del reporte, cada fragmento resaltado lleva el número de su fuente. Los colores no siempre sobreviven a la extracción de texto; si no se distinguen, convierte las páginas en imágenes y míralas.
- Arma una lista de fragmentos marcados: texto, fuente y porcentaje aproximado.
- Si una coincidencia es con un **trabajo de estudiante** («Student Paper»), puede ser una entrega anterior del propio usuario o de su grupo. Turnitin excluye solo las coincidencias de un mismo trabajo entregado varias veces en la misma clase. Si el trabajo se entregó antes en otro curso y quedó guardado en el repositorio estándar, va a coincidir. En los trabajos grupales también es normal que la misma versión la suban varios integrantes. Nada de eso es plagio: lo que corresponde es pedirle al docente que excluya esa fuente. Díselo al usuario y reescribe solo si él lo quiere igual.
- El docente puede configurar Turnitin para excluir las citas entre comillas, la bibliografía y las coincidencias pequeñas (por número de palabras o por porcentaje). Si el estudiante aplica esos filtros en su propia vista, solo cambia lo que él ve; el porcentaje oficial no se mueve.

**Sin reporte:** marca como zonas de riesgo, de mayor a menor:
1. Definiciones de manual o de autores muy citados, sobre todo los textos clásicos de metodología.
2. Antecedentes copiados o resumidos muy cerca del resumen de otra tesis o artículo. Los repositorios universitarios están en internet y Turnitin los compara.
3. Marco teórico armado con párrafos de pocas fuentes.
4. Metodología de fórmula: «la investigación es de tipo aplicada, con enfoque cuantitativo y diseño no experimental de corte transversal…».
5. Realidad problemática con estadísticas y párrafos tomados de informes o noticias.
6. Normas, leyes y estándares parafraseados muy cerca del texto legal.

Las conclusiones, los resultados propios y la discusión suelen ser de bajo riesgo: no los toques si no están marcados.

### Paso 3. Proteger lo que no se toca

Antes de reescribir, marca en cada fragmento:
- **Citas y referencias**: (Autor, 2020), Autor et al. (2019), [12], números de página. Se quedan pegadas a la idea que respaldan.
- **Datos**: cifras, porcentajes, unidades, fechas, p-valores, tamaños de muestra. Ni se redondean ni se precisan («cerca del 8 %» no pasa a «8,2 %»).
- **Términos técnicos y nombres de variables**: «matriz IPERC», «índice de frecuencia», «sistema de gestión», los nombres de las variables del estudio. Un término se escribe igual en todo el documento: no hay rotación de sinónimos.
- **Nombres propios, siglas, normas y estándares**: Ley N.° 29783, D. S. 005-2012-TR, ISO 45001, nombres de empresas, instrumentos y software.
- **Citas textuales entre comillas**: se dejan tal cual. El docente puede excluirlas del porcentaje.
- **Fuerza de las afirmaciones**: «sugiere» no se vuelve «demuestra», «se asocia» no se vuelve «causa», «puede» no se vuelve «debe», «la mayoría» no se vuelve «todos».

Copia a `terminos.txt` los términos y nombres que no se pueden cambiar. El script los ignora al calificar el riesgo de un tramo.

Si en un párrafo los términos protegidos son casi todo el texto, haz una intervención mínima: cambia la estructura alrededor de los términos y acepta que algo coincida.

### Paso 4. Decidir qué hacer con cada fragmento

| Situación | Tratamiento |
|---|---|
| Texto legal o normativo, definición oficial o frase cuyo valor está en la redacción exacta | **Cita textual** entre comillas, con autor, año y página. No se parafrasea una ley. |
| Idea de un autor (definición, hallazgo, argumento) | **Paráfrasis profunda** con su cita (paso 5). |
| Varias fuentes que dicen algo parecido | **Síntesis**: una sola oración o párrafo que las agrupa (técnica H). |
| Antecedente resumido del resumen de otra tesis | Extraer objetivo, método, muestra y hallazgo, y **reescribir empezando por el hallazgo** que importa al estudio del usuario (sección 5). |
| Frase de fórmula (metodología, contexto general) | **Anclar a lo propio del estudio** con datos que ya estén en el documento del usuario. Si no están, reescribir sin inventarlos. |
| Coincidencia con un trabajo propio o del grupo | Avisar (paso 2). Reescribir solo si el usuario quiere. |
| Fragmento ajeno sin cita | Parafrasear y marcar `[CITA PENDIENTE: ¿fuente?]`. |
| Coincidencia de 1 o 2 líneas hechas solo de términos o de una expresión fija | Dejarla. Reescribirla sería forzar el texto. |

**Intensidad:**
- **Ligera**: el párrafo coincide en 1 o 2 tramos cortos. Se reestructuran solo esas oraciones.
- **Media**: coincide más o menos la mitad. Cada oración se reconstruye, manteniendo el orden de las ideas.
- **Profunda** (la opción por defecto para un párrafo muy marcado): síntesis completa, con nuevo orden de ideas y nueva estructura.

### Paso 5. Reescribir con el método de síntesis

Para cada párrafo de intensidad media o profunda:

1. **Entiende la función del párrafo** en el documento: definir, contrastar, justificar, reportar un hallazgo o describir un procedimiento. La reescritura tiene que cumplir la misma función.
2. **Extrae las ideas núcleo** (entre 3 y 6), en notas telegráficas con tus palabras, cada una con sus anclas: cita, dato y término.
3. **Elige otra entrada y otro orden**: empezar por la consecuencia en vez de la causa, por el autor en vez del concepto, por la condición, por el contraste o por el caso particular en vez de la regla general.
4. **Redacta desde las notas, sin mirar el original.** Usa al menos dos técnicas distintas de la sección 4 en cada oración. Cada cita va pegada a la idea que respalda.
5. **Contrasta con el original:**
   - Misma información, nada agregado, nada perdido.
   - Misma fuerza en las afirmaciones.
   - Mismos datos y mismas citas.
   - Largo parecido: entre 80 % y 125 % del original.

Las guías de escritura en español distinguen tres tipos de paráfrasis:
- **Mecánica**: reemplaza palabras por sinónimos con cambios mínimos de sintaxis. No sirve para esta tarea.
- **Constructiva**: reelabora el texto y produce uno nuevo con el mismo sentido. Es la que hace esta skill.
- **De traducción**: transmite en otro idioma la idea, no las palabras. Es válida con cita, siempre que también sea constructiva.

Lo que no funciona, y por qué:
- **Cambiar solo sinónimos** (paráfrasis mecánica) deja la misma estructura y casi siempre quedan tramos de 5 o más palabras iguales. En la prueba de la sección 14, un párrafo «parafraseado» así siguió con 69 % de cobertura. Además, eso es *parcheo* (patchwriting), que muchos reglamentos consideran plagio.
- **Cambiar el orden de las oraciones** sin cambiar cada oración no rompe ninguna coincidencia.
- **Agregar relleno** («Cabe destacar que…», «En este sentido…») alarga el texto, pero las secuencias copiadas siguen dentro.

### Paso 6. Medir con el script y repetir

```bash
python3 similitud.py --nuevo nuevo.txt --fuente original.txt [--fuente fuente1.txt] --proteger terminos.txt
```

- Por defecto, el script excluye el texto entre comillas, las citas parentéticas y numéricas y la lista de referencias, igual que los filtros habituales de Turnitin. Para contarlos, agrega `--incluir-comillas` o `--incluir-bibliografia`.
- **Cobertura**: porcentaje de palabras del texto nuevo que están dentro de tramos de 5 o más palabras idénticas a una fuente, sin distinguir mayúsculas ni tildes.
- **Tramos de riesgo ALTO**: 8 o más palabras iguales, o 4 o más palabras de contenido. Hay que reescribirlos.
- **MEDIO**: tramos cortos con pocas palabras de contenido. Conviene revisarlos.
- **Ignorables**: solo palabras gramaticales, cifras o términos protegidos.

Metas por fragmento reescrito:
- **Listo**: ningún tramo ALTO y cobertura menor que 10 %.
- **Aceptable**: ningún tramo ALTO y cobertura menor que 20 %.

Reescribe los tramos que queden y vuelve a medir. Haz como máximo tres pasadas. Si tras la tercera queda un tramo porque es un término o un nombre fijo («Sistema de Gestión de la Seguridad y Salud en el Trabajo»), agrégalo a `terminos.txt` y déjalo.

**Advertencia para el usuario:** el script solo compara contra las fuentes que se le dan, y su número no es el de Turnitin. Sirve para saber que el fragmento ya no copia a su original, no para predecir el porcentaje final. El umbral aceptable lo fija el docente o el reglamento (sección 12).

### Paso 7. Revisar fidelidad, norma y estilo

1. **Fidelidad**: relee el original y el nuevo uno junto al otro con esta lista:
   - ¿Están todas las ideas núcleo?
   - ¿Se agregó algo?
   - ¿Cambió la fuerza de alguna afirmación?
   - ¿Siguen todas las citas, pegadas a su idea?
   - ¿Siguen todos los datos?
   - ¿Los términos son los mismos que en el resto del documento?
2. **Norma y estilo**: corre el revisor y corrige lo que sea real; es una heurística y puede marcar falsos positivos.
   ```bash
   python3 similitud.py --revisar nuevo.txt
   ```
   Repasa además la sección 7 (norma) y la sección 8 (rastros de IA).
3. **Coherencia con el documento**: misma persona gramatical, mismos tiempos verbales, mismo estilo de cita y mismas siglas ya presentadas. Una sigla se desarrolla la primera vez que aparece en el documento, no en cada párrafo reescrito.

### Paso 8. Entregar

- **Texto corto, pegado en el chat**: primero el texto reescrito, listo para copiar y con los mismos saltos de párrafo. Después, un resumen breve con:
  - cobertura antes y después de cada párrafo;
  - tramos que quedaron y por qué, si quedó alguno;
  - citas pendientes;
  - decisiones tomadas («convertí la definición del reglamento en cita textual»).
- **Archivo .docx**: devuelve un .docx con el mismo formato. Reemplaza solo el texto de los párrafos reescritos y conserva estilos, títulos, tablas, numeración y referencias; si existe la skill de Word, úsala. El resumen va en el chat. Si el usuario lo pide, entrega además una versión con los párrafos cambiados resaltados.
- **Documento largo**: trabaja por secciones y mantén un único `terminos.txt` para todo el documento. Al final, junta en una sola lista todas las `[CITA PENDIENTE]`.
- **Recuérdale al usuario**, en una línea, que lea el resultado y ajuste lo que no suene a él. Turnitin también tiene un detector de IA en español (sección 11), y la voz propia es la mejor manera de que el texto sea suyo. Además, si su curso permite entregas de prueba, que use una para verificar el porcentaje real.
- **En modo guiado**, entrega por fragmento los tramos, las ideas núcleo y las sugerencias de estructura. Cuando el usuario mande su versión, mídela y comenta lo que quede pendiente.

---

## 4. Técnicas del español

Combina varias técnicas en cada oración; una sola casi nunca basta. Los ejemplos son ilustrativos.

### A. Reorganizar la información

El español admite un orden de palabras flexible: aprovéchalo. Puedes llevar al inicio el complemento, la condición, el autor o la consecuencia.

> **Original:** La capacitación en seguridad reduce los accidentes laborales cuando se adapta a las tareas reales de cada puesto (Pérez, 2019).
> **Reescrito:** Pérez (2019) sostiene que los accidentes laborales disminuyen si la capacitación en seguridad se ajusta a lo que realmente se hace en cada puesto.

Se cambió la entrada (autor primero), el verbo (reduce → disminuyen, con otro sujeto) y la estructura de la condición. Los términos se mantuvieron.

Otras maneras de reorganizar:
- causa → efecto pasa a efecto ← causa;
- regla general → caso pasa a caso → regla general;
- afirmación → condición pasa a condición → afirmación.

### B. Cambiar la categoría gramatical

Pasar de verbo a sustantivo y al revés, de adjetivo a sustantivo, de adverbio a adjetivo.

> **Original:** Las empresas que implementan sistemas de gestión registran menos incidentes.
> **Reescrito:** La implementación de sistemas de gestión se asocia con un menor número de incidentes registrados.

La nominalización da un tono académico, pero en exceso lo vuelve pesado: no encadenes más de dos sustantivos abstractos seguidos («la mejora de la gestión de la implementación…»).

### C. Cambiar la voz

Puedes alternar entre activa, pasiva refleja e impersonal con «se». La pasiva perifrástica («fue realizado por») úsala poco: en español suena traducida.

> **Original:** Los investigadores aplicaron una encuesta a 120 operarios.
> **Reescrito:** Se encuestó a 120 operarios.

### D. Cambiar la arquitectura de la oración

Puedes pasar entre subordinada, coordinada y yuxtapuesta; convertir una oración de relativo en una aposición o en un participio; dividir una oración larga o fusionar dos cortas.

> **Original:** Debido a que la matriz no se actualizó, los nuevos peligros no fueron identificados.
> **Reescrito:** La matriz no se actualizó, y por eso los nuevos peligros quedaron sin identificar.

Alterna oraciones largas y cortas. Un párrafo con todas las oraciones del mismo largo suena mecánico.

### E. Léxico con criterio

- **Sinónimos solo si significan lo mismo en ese contexto**: «implementar» por «poner en marcha» funciona; «riesgo» por «peligro» no, porque en seguridad y salud en el trabajo son conceptos distintos.
- Usa hiperónimos e hipónimos cuando el sentido lo permite: «trabajadores» por «personal».
- Una perífrasis puede reemplazar a un verbo: «inciden en» por «tienen efecto sobre». No abuses de «llevar a cabo» ni de «realizar».
- Un sinónimo nunca reemplaza un término técnico, el nombre de una variable o el nombre de un instrumento. Revisa la lista de falsos sinónimos técnicos de la sección 13.

### F. Cambiar el ángulo

Esta es la técnica más eficaz para un párrafo muy marcado. Consiste en contar lo mismo desde otro punto de vista:
- **De qué es a para qué sirve**: «El IPERC es un proceso para identificar peligros» pasa a «Para reconocer los peligros de cada tarea, las organizaciones recurren al IPERC».
- **De qué se hace a cómo se hace**, describiendo la secuencia con verbos de acción.
- **De problema a solución** o de solución a problema.
- **De afirmación a negación de lo contrario**, solo si es exactamente equivalente: «El uso del EPP es obligatorio en zonas de riesgo» pasa a «En zonas de riesgo no se puede trabajar sin EPP».

### G. Cambiar el modo de citar

- **De cita textual a paráfrasis.** La cita textual del original es: Gómez (2021, p. 45) afirma que «la cultura preventiva no se impone, se construye». La paráfrasis queda: Para Gómez (2021), una cultura preventiva surge de un proceso gradual y no de una imposición. Conserva la página si el estilo lo recomienda; APA 7 la sugiere en las paráfrasis cuando ayuda a ubicar el pasaje.
- **Cada verbo de cita tiene un matiz; elígelo según lo que hace el autor:**
  - neutros: sostiene, plantea, señala, propone, describe;
  - de concesión: reconoce, admite;
  - de advertencia: advierte, alerta;
  - de evidencia: demuestra, comprueba (solo si el autor efectivamente lo demostró).

  No cambies un verbo por otro de distinta fuerza.
- **Puedes alternar entre cita narrativa** («Pérez (2019) sostiene…») **y parentética** («…(Pérez, 2019)»).
- **Una paráfrasis larga de una sola fuente se cita una vez.** En APA 7, si un párrafo entero parafrasea a un mismo autor, la cita va en la primera oración y no se repite en cada una, siempre que el contexto deje claro que se sigue hablando de esa fuente y que el párrafo no mezcle otras fuentes ni citas textuales. Si cambias de fuente o empiezas otro párrafo, vuelve a citar.

Para variar conectores y verbos de cita sin cambiar el sentido, usa los bancos de la sección 13.

### H. Sintetizar varias fuentes

> **Original** (tres oraciones calcadas, una por autor):
> Ramírez (2018) indica que la supervisión deficiente causa accidentes. Torres (2020) señala que la falta de supervisión aumenta los incidentes. Vega (2021) concluye que la supervisión influye en la accidentabilidad, aunque depende del tamaño de la obra.
>
> **Reescrito:** Varios estudios coinciden en que la calidad de la supervisión influye en la accidentabilidad en obra (Ramírez, 2018; Torres, 2020). Vega (2021) llega a una conclusión similar, aunque precisa que el efecto varía según el tamaño del proyecto.

La síntesis elimina las coincidencias con cada fuente y además mejora el texto: es lo que se espera en un marco teórico.

---

## 5. Tipos de texto frecuentes

**Definiciones de manual.** Aplica las técnicas F (para qué sirve) y A (entrada por el autor), y mantén la cita. Si la definición es normativa (ley, reglamento, norma ISO), va como cita textual. Si el documento usa varias definiciones del mismo concepto, sintetízalas (técnica H) y di en qué se diferencian.

**Antecedentes** («Autor (año), en su tesis titulada…, tuvo como objetivo…, la metodología fue…, se concluyó que…»). Esta estructura se copia tal cual de los resúmenes y es la principal fuente de similitud en las tesis. Haz esto:
1. Extrae objetivo, contexto (país y sector), método, muestra, hallazgo principal y la cifra clave.
2. Empieza por el hallazgo o por el contexto, no por «tuvo como objetivo».
3. Comprime el método en una frase.
4. Deja el título de la tesis solo si el formato de la universidad lo exige; el título siempre coincide.
5. Si el documento ya dice qué relación tiene ese antecedente con el estudio, mantenla. Si no lo dice, no la inventes; como mucho, sugiérela al usuario aparte.

**Metodología de fórmula.** Ancla cada etiqueta a lo que el documento dice del estudio:

> **Original:** La investigación es de tipo aplicada, con enfoque cuantitativo y diseño no experimental de corte transversal.
>
> **Reescrito** (usando solo datos del propio documento): El estudio busca resolver un problema concreto de seguridad en la planta de la empresa, por lo que es aplicado. Las variables se miden numéricamente, lo que corresponde a un enfoque cuantitativo. Esa medición se hace una sola vez y sin manipular las variables, es decir, con un diseño no experimental transversal.

Si una frase de fórmula tiene una sola línea, verifica primero si de verdad está marcada: las coincidencias pequeñas a veces se excluyen.

**Realidad problemática con estadísticas.** Las cifras y su fuente se quedan. Cambia el marco: lo que la cifra implica para el problema, el orden de las cifras o la comparación entre ellas. No agregues cifras nuevas.

**Normas y estándares.** Lo obligatorio va como cita textual breve. Lo explicativo se parafrasea con la cita de la norma, sin cambiar lo que obliga y lo que permite: «debe» no se vuelve «puede».

**Marco teórico armado con pocas fuentes.** Reorganiza por temas en lugar de autor por autor. Aplica la técnica H y alterna citas narrativas y parentéticas.

---

## 6. Escala de calidad

| Original | Insuficiente (parcheo) | Excesivo (cambia sentido o registro) | Adecuado |
|---|---|---|---|
| El IPERC permite identificar los peligros asociados a cada actividad. | El IPERC posibilita identificar los peligros vinculados a cada actividad. | El IPERC sirve para ver qué cosas pueden salir mal en el trabajo. *(coloquial)* | Cada actividad tiene peligros propios, y el IPERC es la herramienta con la que se reconocen. |
| Los resultados evidencian una relación significativa entre la capacitación y el desempeño (p < 0,05). | Los hallazgos evidencian una relación significativa entre la capacitación y el rendimiento (p < 0,05). *(cambió el nombre de la variable)* | Los resultados demuestran que la capacitación mejora el desempeño. *(pasa de correlación a causa y pierde el dato)* | Se halló una relación estadísticamente significativa entre capacitación y desempeño (p < 0,05). |
| Según Ramírez (2018), la falta de supervisión es la principal causa de accidentes en obra. | Según Ramírez (2018), la ausencia de supervisión es la principal causa de accidentes en obra. | La falta de supervisión causa la mayoría de accidentes en obra. *(pierde la cita y generaliza)* | Ramírez (2018) identifica la supervisión deficiente como el factor que más contribuye a los accidentes en obra. |

---

## 7. Norma del español: errores que no se deben introducir

- **Dequeísmo**: «sostiene de que» debe ser «sostiene que».
- **Queísmo**: «a pesar que» debe ser «a pesar de que»; «se dio cuenta que» debe ser «se dio cuenta de que».
- **Gerundio de posterioridad**: «Se aplicó la encuesta, obteniendo resultados…» debe ser «Se aplicó la encuesta y se obtuvieron resultados…».
- **«El mismo» como pronombre**: «la gestión del mismo» debe ser «su gestión» o «la gestión del sistema».
- **Locuciones censuradas**:
  - «en base a» debe ser «con base en» o «sobre la base de»;
  - «en relación a» debe ser «en relación con» o «con relación a»;
  - «en función a» debe ser «en función de»;
  - «a nivel de» solo si hay niveles reales.
- **Puntuación**: no va coma entre sujeto y verbo. Los conectores parentéticos («sin embargo», «no obstante», «por ello») van entre comas.
- **Mayúsculas**: en los títulos de obras, solo la inicial y los nombres propios; meses y días van en minúscula.
- **Pasiva perifrástica en cadena** («fue realizado… fue aplicado…»): pásala a pasiva refleja.
- **Comodines**: no abuses de «realizar», «dicho/a», «el cual».
- **Anglicismos de sintaxis**: «aplicar para» debe ser «postular a» o «solicitar»; «jugar un rol» debe ser «cumplir una función».
- **Concordancia y tiempos verbales**: deben mantenerse coherentes en todo el párrafo.

---

## 8. Rastros de IA que no se deben introducir

La meta no es «humanizar», pero una reescritura llena de estas fórmulas suena generada por IA, y muchos docentes también revisan eso.

- **Aperturas genéricas**: «En un mundo cada vez más…», «En la actualidad…», «En el dinámico contexto…».
- **Muletillas**: «Cabe destacar que», «Es importante señalar», «En este sentido», «Asimismo» al inicio de cada párrafo.
- **Frases infladas**: «juega un papel crucial», «enfoque integral u holístico», «sinergia», «robusto», «potenciar», «pilar fundamental», «clave» como adjetivo en todas partes.
- **Esquemas repetidos**: tríadas automáticas («eficiente, eficaz y sostenible»), «no solo… sino también» en cada párrafo, cierres que repiten lo dicho.
- **Rayas (—)** usadas para intercalar. En el texto académico se usan comas o paréntesis.
- **Ritmo mecánico**: oraciones y párrafos del mismo largo.
- **Atribuciones vagas** («diversos estudios señalan») sin cita.

Si el usuario dio textos suyos, imita su voz: el largo medio de sus oraciones, sus conectores, su persona gramatical y su forma de citar.

---

## 9. Lo que puede quedar igual

- Términos técnicos, nombres de variables, siglas, nombres propios y títulos de normas.
- Citas textuales entre comillas, con su referencia.
- Tramos cortos de palabras gramaticales («de la», «en el marco de los»).
- La lista de referencias: coincide siempre y suele excluirse.

Forzar estos casos solo empeora el texto.

---

## 10. Errores comunes al usar esta skill

- Reescribir el documento entero cuando solo estaban marcados dos capítulos.
- Entregar sin medir.
- Corregir un tramo y crear otro igual con la misma fuente. Por eso se mide después de cada pasada.
- Olvidar que una sigla ya estaba desarrollada antes y volver a desarrollarla.
- Dejar el texto más largo que el original con frases vacías.
- Cambiar el tiempo verbal: un proyecto en futuro no puede quedar mezclado con frases en pasado.

---

## 11. Lo que hay que saber de Turnitin

- **Qué mide el índice de similitud**: el porcentaje del texto entregado que coincide con fuentes de su base, que incluye internet, revistas y publicaciones, y trabajos entregados antes por estudiantes. Un índice alto no prueba plagio y uno bajo no lo descarta: el texto bien citado también aparece marcado como coincidencia.
- **Filtros**: el docente puede excluir las citas entre comillas, la bibliografía y las coincidencias pequeñas (por número de palabras o por porcentaje). Los filtros que aplica el estudiante en su propia vista son temporales y no cambian el índice oficial.
- **Coincidencias con trabajos propios**: solo se excluyen solas cuando el mismo trabajo se entrega varias veces en la misma clase. Una entrega anterior en otro curso, guardada en el repositorio estándar, va a coincidir; el docente puede excluirla.
- **Coincidencias traducidas** (Translated Matching): es una función opcional que la institución contrata y el docente activa en cada tarea. Traduce al inglés los textos en español y los compara con la base. Por eso, traducir literalmente un artículo en inglés no evita la coincidencia; lo correcto es una paráfrasis constructiva con la cita del original.
- **Banderas** (Flags): Turnitin marca dos manipulaciones.
  - Las letras de otros alfabetos puestas en lugar de las latinas; además las revierte automáticamente, así que no cambian el índice.
  - El texto oculto, como comillas invisibles o letras en blanco metidas entre palabras.

  El docente ve las dos.
- **Detección de escritura con IA**: funciona en español desde septiembre de 2024. Desde julio de 2024, el modelo distingue el texto generado por IA y luego parafraseado con herramientas de IA. Desde agosto de 2025 detecta también el uso de herramientas «humanizadoras» (bypassers). La propia Turnitin indica que ese puntaje no debe ser la única base para sancionar a un estudiante.

**Consecuencias para esta skill:**
- Una reescritura hecha por un modelo de lenguaje puede subir el indicador de IA aunque baje la similitud.
- Por eso nunca se usan trucos de humanizador.
- Si hay textos del usuario, se imita su voz.
- Siempre se recomienda que el usuario lea el resultado y lo ajuste.
- El modo guiado (sección 2) deja la redacción final en manos del usuario.

---

## 12. Límites de originalidad: el caso de la UNI

Cada universidad fija su propio límite, y en los trabajos de curso lo fija el docente. Si el límite importa para la tarea, pregúntalo.

En la Universidad Nacional de Ingeniería, el reglamento RE-012/VRA-003 de otorgamiento del grado de bachiller y del título profesional (segunda versión, R.C.U. N.° 0651-2026-UNI) establece:

| Trabajo | Límite de coincidencia |
|---|---|
| Trabajo de investigación para el bachillerato (curso Taller de Investigación) | 20 % o menos |
| Tesis y trabajo de suficiencia profesional | 15 % o menos |
| Trabajo final del curso de actualización profesional | 10 % o menos |

- La revisión del trabajo de investigación la hace el asesor especialista. La de tesis y trabajos de suficiencia, la Comisión de Grados y Títulos de la facultad. Ambos usan el software detector que establece la UNI.
- Si el reporte supera el límite, el trabajo se devuelve para corregirlo. El interesado tiene 20 días útiles para entregarlo corregido y solo 3 oportunidades; si no lo logra, el trabajo se considera desaprobado.

Como las oportunidades son limitadas, apunta con margen por debajo del límite, no justo al borde.

---

## 13. Bancos para redactar en español

### Conectores por función

| Función | Opciones | Cuidado |
|---|---|---|
| Adición | además, asimismo, también, a ello se suma, por su parte | «asimismo» no al inicio de cada párrafo |
| Contraste | sin embargo, no obstante, en cambio, por el contrario, ahora bien, con todo | «en cambio» opone dos cosas; «no obstante» matiza lo anterior |
| Concesión | aunque, si bien, a pesar de que, aun cuando | «si bien» va con indicativo; nunca «a pesar que» |
| Causa | porque, ya que, dado que, puesto que, debido a que, como (al inicio de la oración) | «debido a» + sustantivo; «debido a que» + verbo |
| Consecuencia | por eso, por ello, por lo tanto, en consecuencia, de ahí que | «de ahí que» exige subjuntivo |
| Condición | si, siempre que, en caso de que, con tal de que | «siempre que» y «en caso de que» van con subjuntivo; nunca «en caso que» |
| Finalidad | para, con el fin de, a fin de que, para que | «para que» y «a fin de que» van con subjuntivo |
| Ejemplificación | por ejemplo, así, en particular, tal es el caso de | |
| Reformulación | es decir, o sea, en otras palabras, dicho de otro modo | «o sea» es más coloquial |
| Cierre | en suma, en síntesis, en definitiva | no repitas «en conclusión» en cada sección |

### Verbos para introducir lo que dice un autor

| Lo que hace el autor | Verbos |
|---|---|
| Expone sin valorar | señala, indica, describe, explica, expone |
| Defiende una postura | sostiene, afirma, argumenta, defiende |
| Propone | propone, sugiere, plantea |
| Concede | reconoce, admite, acepta |
| Advierte | advierte, alerta |
| Encuentra o reporta | halla, encuentra, reporta, observa, identifica |
| Prueba con datos | demuestra, comprueba, evidencia |
| Concluye | concluye, deduce, infiere |
| Critica | cuestiona, objeta, discute, refuta |

El verbo debe reflejar lo que el autor hizo de verdad:
- «sugiere» es más débil que «demuestra»;
- «refuta» implica que probó lo contrario;
- «demuestra» solo va si el autor presentó evidencia empírica.

### Falsos sinónimos técnicos: no se intercambian

- **Peligro / riesgo** (seguridad y salud en el trabajo): el peligro es la fuente con potencial de causar daño; el riesgo combina la probabilidad de que ocurra con la gravedad del daño.
- **Incidente / accidente**: el accidente es un incidente que terminó en lesión o daño a la salud.
- **Eficacia / eficiencia / efectividad**: la eficacia es lograr lo planificado; la eficiencia es la relación entre el resultado y los recursos usados. La efectividad suele combinar ambas en los textos de gestión; usa la definición del documento.
- **Proceso / procedimiento**: el procedimiento es la forma especificada de llevar a cabo un proceso.
- **Acción correctiva / acción preventiva / corrección**: no son lo mismo en sistemas de gestión.
- **Variable / dimensión / indicador**: son niveles distintos de la operacionalización.
- **Población / muestra**, **validez / confiabilidad**, **correlación / causalidad**.
- **Significativo** (estadístico) / **importante**.
- **Costo / gasto**, **ingreso / utilidad**, **demanda / ventas**: no son equivalentes en finanzas ni en cadena de suministro.
- **Capacitación / entrenamiento / formación**: la normativa peruana de seguridad y salud en el trabajo usa «capacitación»; mantén el término que usa el documento.

Regla general: si el documento define un término, se usa exactamente esa forma en todo el texto.

---

## 14. Ejemplo completo

**Original** (dos párrafos de un marco teórico):

> La identificación de peligros, evaluación de riesgos y determinación de controles (IPERC) es un proceso sistemático que permite reconocer las condiciones del trabajo que pueden causar daño a la salud de los trabajadores. La normativa peruana establece que el empleador debe actualizar el IPERC como mínimo una vez al año o cuando cambien las condiciones de trabajo (Ministerio de Trabajo y Promoción del Empleo, 2012).
>
> En el sector construcción, la aplicación del IPERC reduce la frecuencia de accidentes incapacitantes, ya que obliga a analizar cada tarea antes de ejecutarla (Quispe y Rojas, 2020). Sin embargo, su efectividad depende de la participación de los trabajadores en la elaboración de la matriz y de la capacitación que reciben los supervisores.

**Parcheo con sinónimos (no sirve).** «…es un procedimiento sistemático que posibilita reconocer las condiciones del trabajo que pueden ocasionar daño…». El script mide 68,9 % de cobertura y deja 4 tramos ALTO; el más largo tiene 26 palabras.

**Términos protegidos:** IPERC, identificación de peligros, evaluación de riesgos, accidentes incapacitantes.

**Ideas núcleo:**
1. El IPERC sirve para reconocer las condiciones de trabajo que dañan la salud. Sigla: identificación de peligros, evaluación de riesgos y determinación de controles.
2. La norma obliga a actualizarlo como mínimo una vez al año y cuando cambian las condiciones (MTPE, 2012).
3. En construcción reduce los accidentes incapacitantes porque obliga a analizar cada tarea antes (Quispe y Rojas, 2020).
4. Su efectividad depende de la participación de los trabajadores en la matriz y de la capacitación de los supervisores.

**Reescrito:**

> Reconocer qué condiciones de una labor podrían afectar la salud del personal es el propósito del IPERC, sigla que agrupa la identificación de peligros, la evaluación de riesgos y la definición de controles. La normativa peruana obliga al empleador a revisar esta herramienta por lo menos una vez por año, y también cada vez que varíen las circunstancias en que se trabaja (Ministerio de Trabajo y Promoción del Empleo, 2012).
>
> En obras de construcción, Quispe y Rojas (2020) atribuyen a su uso una menor frecuencia de accidentes incapacitantes, porque cada actividad debe examinarse antes de iniciarse. Ese efecto, con todo, no se produce solo: depende de que los trabajadores intervengan al elaborar la matriz y de que los supervisores hayan sido capacitados.

**Resultado del script:** 0,0 % de cobertura, ningún tramo de 5 o más palabras iguales, 8,5 % de trigramas compartidos (términos y palabras gramaticales). Veredicto: BIEN. Se mantuvieron todas las ideas, citas y términos, y no se agregó ningún dato.

---

## 15. Script `similitud.py`

Créalo una vez por sesión con este contenido exacto (`Write` o `cat > similitud.py`) y ejecútalo con `python3`. Usa solo la biblioteca estándar.
- **Archivos que lee**: .txt y .md en UTF-8, y .docx directamente. Si el texto viene de un PDF, extráelo antes a .txt.
- **El modo `--revisar` señala**:
  - muletillas y rastros de IA;
  - errores de norma (dequeísmo, queísmo, «el mismo», gerundio de posterioridad, locuciones censuradas);
  - exceso de conectores;
  - nominalización excesiva;
  - oraciones que empiezan igual;
  - una misma cita repetida dentro de un párrafo.

```python
#!/usr/bin/env python3
"""
similitud.py: mide cuánto texto comparte una reescritura con su(s) fuente(s).

Busca secuencias de palabras idénticas (después de normalizar mayúsculas y
tildes), que es lo que marcan los detectores de similitud como Turnitin.
No reproduce el porcentaje de Turnitin: estima el riesgo y señala qué
fragmentos siguen iguales para seguir trabajándolos.

Uso:
  python3 similitud.py --nuevo nuevo.txt --fuente original.txt [--fuente otra.txt ...]
                       [--min 5] [--proteger terminos.txt]
                       [--incluir-comillas] [--incluir-bibliografia] [--json]
  python3 similitud.py --revisar nuevo.txt     # solo revisa muletillas y norma

Acepta .txt o .md en UTF-8 y .docx (lee el texto de los párrafos).
Para PDF, extrae antes el texto a .txt.
"""
import argparse
import html
import json
import re
import sys
import unicodedata
import zipfile
from collections import Counter, defaultdict
from pathlib import Path

# Palabras gramaticales: no cuentan como "palabras de contenido" de un tramo.
STOP = set("""
a al algo alguna algunas alguno algunos ante antes aquel aquella aquellas aquellos
asi aun bajo bien cada como con contra cual cuales cualquier cuando cuya cuyas cuyo
cuyos de del desde donde dos durante e el ella ellas ello ellos en entre era eran
es esa esas ese eso esos esta estaba estan estar estas este esto estos fue fueron
ha haber habia han hasta hay hace hacen la las le les lo los mas me mediante mi
mientras misma mismas mismo mismos mucho muy ni no nos o otra otras otro otros para
pero poco por porque pues que quien quienes se sea sean segun ser si sido siempre
sin sino sobre son su sus tal tambien tan tanto te tiene tienen todo toda todas
todos tras tu u un una unas uno unos y ya
""".split())

BREAK = "\x00"  # separador que corta tramos (comillas, citas, párrafos)


def leer(ruta: str) -> str:
    """Lee .txt/.md (UTF-8) o .docx (un párrafo de Word = un párrafo separado por línea en blanco)."""
    p = Path(ruta)
    if p.suffix.lower() == ".docx":
        xml = zipfile.ZipFile(p).read("word/document.xml").decode("utf-8")
        parrafos = []
        for par in re.findall(r"<w:p[ >].*?</w:p>", xml, flags=re.S):
            par = re.sub(r"<w:tab/>", "\t", par)
            par = re.sub(r"<w:br/>", "\n", par)
            texto = "".join(re.findall(r"<w:t(?: [^>]*)?>(.*?)</w:t>", par, flags=re.S))
            texto = html.unescape(texto).strip()
            if texto:
                parrafos.append(texto)
        return "\n\n".join(parrafos)
    try:
        return p.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        return p.read_text(encoding="latin-1")


def quitar_tildes(s: str) -> str:
    s = unicodedata.normalize("NFKD", s)
    return "".join(c for c in s if not unicodedata.combining(c)).lower()


def tapar(texto: str, patron: str, flags=0) -> str:
    """Reemplaza cada coincidencia por un separador del mismo largo."""
    return re.sub(patron, lambda m: "|" + " " * (len(m.group()) - 1), texto, flags=flags)


def preparar(texto: str, incluir_comillas: bool, incluir_biblio: bool) -> str:
    if not incluir_biblio:
        m = re.search(r"^\s*(referencias( bibliogr[aá]ficas)?|bibliograf[ií]a|fuentes consultadas)\s*$",
                      texto, flags=re.I | re.M)
        if m:
            texto = texto[:m.start()] + "|" + " " * (len(texto) - m.start() - 1)
    if not incluir_comillas:
        texto = tapar(texto, r"“[^”]{3,}”|«[^»]{3,}»|\"[^\"\n]{3,}\"")
    # Citas parentéticas tipo (Autor, 2020, p. 4) o (Autor et al., 2019a)
    texto = tapar(texto, r"\([^()]*\b(1[89]|20)\d{2}[a-z]?\b[^()]*\)")
    # Citas numéricas [3], [4-7]
    texto = tapar(texto, r"\[\d+(?:[\-–,]\s*\d+)*\]")
    # Saltos de párrafo
    texto = tapar(texto, r"\n\s*\n")
    return texto


def tokenizar(texto: str):
    """Devuelve [(forma_normalizada, inicio, fin)]; los separadores son únicos."""
    toks = []
    for i, m in enumerate(re.finditer(r"[^\W_]+|\|", texto)):
        if m.group() == "|":
            toks.append((f"{BREAK}{i}", m.start(), m.end()))
        else:
            toks.append((quitar_tildes(m.group()), m.start(), m.end()))
    return toks


def cargar_protegidos(ruta):
    if not ruta:
        return set()
    palabras = set()
    for linea in Path(ruta).read_text(encoding="utf-8").splitlines():
        for w in re.findall(r"[^\W_]+", linea):
            palabras.add(quitar_tildes(w))
    return palabras


def tramos_comunes(nuevo, fuente, minimo):
    """Tramos máximos de palabras idénticas entre nuevo y fuente (longitud >= minimo)."""
    k = 3 if minimo >= 3 else minimo
    indice = defaultdict(list)
    fw = [t[0] for t in fuente]
    for j in range(len(fw) - k + 1):
        clave = tuple(fw[j:j + k])
        if any(w.startswith(BREAK) for w in clave):
            continue
        indice[clave].append(j)
    nw = [t[0] for t in nuevo]
    candidatos = []
    for i in range(len(nw) - k + 1):
        clave = tuple(nw[i:i + k])
        for j in indice.get(clave, ()):
            if i > 0 and j > 0 and nw[i - 1] == fw[j - 1]:
                continue  # no es el inicio del tramo máximo
            largo = k
            while (i + largo < len(nw) and j + largo < len(fw)
                   and nw[i + largo] == fw[j + largo]
                   and not nw[i + largo].startswith(BREAK)):
                largo += 1
            if largo >= minimo:
                candidatos.append((largo, i, j))
    # Selección voraz: primero los más largos, sin solapar en el texto nuevo.
    candidatos.sort(key=lambda x: (-x[0], x[1]))
    usado = [False] * len(nw)
    elegidos = []
    for largo, i, j in candidatos:
        if any(usado[i:i + largo]):
            # recorta al trozo libre más largo
            libre, mejor, ini = 0, (0, 0), i
            for p in range(i, i + largo):
                if not usado[p]:
                    libre += 1
                    if libre > mejor[0]:
                        mejor = (libre, p - libre + 1)
                else:
                    libre = 0
            largo, ini = mejor
            if largo < minimo:
                continue
            j += ini - i
            i = ini
        for p in range(i, i + largo):
            usado[p] = True
        elegidos.append((i, j, largo))
    elegidos.sort(key=lambda x: x[1])
    return elegidos, usado


def ngramas(ws, n):
    return {tuple(ws[i:i + n]) for i in range(len(ws) - n + 1)
            if not any(w.startswith(BREAK) for w in ws[i:i + n])}


def analizar(args):
    texto_nuevo = leer(args.nuevo)
    prot = cargar_protegidos(args.proteger)
    nuevo_prep = preparar(texto_nuevo, args.incluir_comillas, args.incluir_bibliografia)
    nuevo = tokenizar(nuevo_prep)
    palabras_nuevo = [t for t in nuevo if not t[0].startswith(BREAK)]
    total = len(palabras_nuevo)
    if total == 0:
        sys.exit("El texto nuevo está vacío después de excluir comillas y citas.")

    resultado = {"palabras_analizadas": total, "fuentes": [], "tramos": []}
    cubierto_global = [False] * len(nuevo)
    nw = [t[0] for t in nuevo]

    for ruta in args.fuente:
        texto_f = leer(ruta)
        fuente = tokenizar(preparar(texto_f, args.incluir_comillas, args.incluir_bibliografia))
        elegidos, usado = tramos_comunes(nuevo, fuente, args.min)
        fw = [t[0] for t in fuente]
        cubiertas = sum(1 for p, u in enumerate(usado) if u)
        for p, u in enumerate(usado):
            if u:
                cubierto_global[p] = True
        info = {
            "fuente": ruta,
            "cobertura_pct": round(100 * cubiertas / total, 1),
            "ngramas_3_compartidos_pct": 0.0,
            "ngramas_5_compartidos_pct": 0.0,
            "tramo_mas_largo": max((l for _, _, l in elegidos), default=0),
        }
        for n in (3, 5):
            a, b = ngramas(nw, n), ngramas(fw, n)
            info[f"ngramas_{n}_compartidos_pct"] = round(100 * len(a & b) / len(a), 1) if a else 0.0
        resultado["fuentes"].append(info)
        for i, j, largo in elegidos:
            ws = nw[i:i + largo]
            contenido = [w for w in ws if w not in STOP and w not in prot and not w.isdigit()]
            if not contenido:
                riesgo = "ignorable"   # solo palabras gramaticales, cifras o términos protegidos
            elif largo >= 8 or len(contenido) >= 4:
                riesgo = "alto"
            else:
                riesgo = "medio"
            ini, fin = nuevo[i][1], nuevo[i + largo - 1][2]
            resultado["tramos"].append({
                "fuente": ruta, "palabras": largo, "contenido": len(contenido),
                "riesgo": riesgo, "texto": texto_nuevo[ini:fin],
            })

    resultado["cobertura_total_pct"] = round(
        100 * sum(1 for p, t in enumerate(nuevo) if cubierto_global[p] and not t[0].startswith(BREAK)) / total, 1)

    # Cobertura por párrafo del texto nuevo
    parrafos = []
    pos = 0
    for bloque in re.split(r"(\n\s*\n)", texto_nuevo):
        if bloque.strip() and not re.fullmatch(r"\n\s*\n", bloque):
            ini, fin = pos, pos + len(bloque)
            idx = [p for p, t in enumerate(nuevo) if not t[0].startswith(BREAK) and ini <= t[1] < fin]
            if idx:
                cub = sum(1 for p in idx if cubierto_global[p])
                parrafos.append({"parrafo": len(parrafos) + 1, "palabras": len(idx),
                                 "cobertura_pct": round(100 * cub / len(idx), 1),
                                 "inicio": bloque.strip()[:60]})
        pos += len(bloque)
    resultado["parrafos"] = parrafos
    resultado["veredicto"] = veredicto(resultado)
    return resultado


def veredicto(r):
    altos = [t for t in r["tramos"] if t["riesgo"] == "alto"]
    cob = r["cobertura_total_pct"]
    if not altos and cob < 10:
        return "BIEN: no quedan tramos de alto riesgo y la cobertura es baja."
    if not altos and cob < 20:
        return "ACEPTABLE: sin tramos de alto riesgo; revisa los de riesgo medio si quieres bajar más."
    return f"FALTA: {len(altos)} tramo(s) de alto riesgo y {cob}% de cobertura; reescribe esos tramos."


def imprimir(r):
    print("=" * 64)
    print(f"Palabras analizadas en el texto nuevo: {r['palabras_analizadas']}")
    print(f"Cobertura total (tramos de >= {ARGS.min} palabras iguales): {r['cobertura_total_pct']}%")
    for f in r["fuentes"]:
        print(f"\nFuente: {f['fuente']}")
        print(f"  cobertura {f['cobertura_pct']}% · trigramas compartidos {f['ngramas_3_compartidos_pct']}%"
              f" · 5-gramas compartidos {f['ngramas_5_compartidos_pct']}% · tramo más largo {f['tramo_mas_largo']} palabras")
    if len(r["parrafos"]) > 1:
        print("\nPor párrafo:")
        for p in r["parrafos"]:
            print(f"  §{p['parrafo']:>2} {p['cobertura_pct']:>5}%  ({p['palabras']} pal.)  {p['inicio']}…")
    tramos = [t for t in r["tramos"] if t["riesgo"] != "ignorable"]
    if tramos:
        print("\nTramos que siguen iguales (alto primero):")
        orden = {"alto": 0, "medio": 1}
        for t in sorted(tramos, key=lambda t: (orden[t["riesgo"]], -t["palabras"])):
            texto = " ".join(t["texto"].split())
            print(f"  [{t['riesgo'].upper():5} · {t['palabras']} pal.] «{texto}»")
    ign = sum(1 for t in r["tramos"] if t["riesgo"] == "ignorable")
    if ign:
        print(f"\n({ign} tramo(s) ignorables: solo palabras gramaticales, cifras o términos protegidos)")
    print("\n" + r["veredicto"])
    print("=" * 64)


# ---------- Revisión de muletillas, rastros de IA y norma ----------
REVISION = [
    (r"\bcabe (destacar|se[ñn]alar|mencionar|resaltar|recalcar)\b", "muletilla: di la idea directamente"),
    (r"\bes (importante|fundamental|necesario) (destacar|se[ñn]alar|mencionar|resaltar|recalcar)\b", "muletilla: di la idea directamente"),
    (r"\bjuegan? un (papel|rol) (crucial|fundamental|clave|importante|esencial|vital)\b", "frase hecha (rastro típico de IA): di qué hace exactamente"),
    (r"\ben un mundo (cada vez m[aá]s|en constante)\b", "apertura genérica (rastro típico de IA)"),
    (r"\b(hol[ií]stico|sinergias?|robust[oa]s?)\b", "palabra inflada (rastro típico de IA): usa una más precisa"),
    (r"\ben base a\b", "norma: «con base en» o «sobre la base de»"),
    (r"\ben relaci[oó]n a\b", "norma: «en relación con» o «con relación a»"),
    (r"\ben funci[oó]n a\b", "norma: «en función de»"),
    (r"\ba nivel de\b", "norma: solo si hay niveles reales; si no, «en», «en cuanto a»"),
    (r"\bpor contra\b", "norma: «en cambio» o «por el contrario»"),
    (r"\b(afirma|afirman|sostiene|sostienen|se[ñn]ala|se[ñn]alan|indica|indican|plantea|plantean|considera|consideran|opina|opinan|piensa|piensan|cree|creen|menciona|mencionan|manifiesta|manifiestan|concluye|concluyen) de que\b", "dequeísmo: quita «de»"),
    (r"\b(a pesar|darse cuenta|se dio cuenta|se dieron cuenta|estar seguro|est[aá]n? seguros?|en caso) que\b", "queísmo: falta «de»"),
    (r"\b(del|de la|de los|de las|al|a la|a los|a las|en el|en la|con el|con la|por el|por la|para el|para la) mism[oa]s?\s*[\.,;:)]", "«el mismo» como pronombre: usa «este», «su» o repite el sustantivo"),
    (r"\b(fue|fueron|ha sido|han sido) (realizad|desarrollad|llevad|efectuad|implementad|aplicad|elaborad|ejecutad)[oa]s?\b", "pasiva perifrástica: suele sonar mejor la pasiva refleja («se realizó»)"),
    (r",\s*\w+(ando|iendo)\b[^.]{0,60}\b(resultad|obteni|logr|alcanz)", "posible gerundio de posterioridad («…, obteniendo…»): usa «y se obtuvo» o punto y seguido"),
]
CONECTORES = r"\b(asimismo|adem[aá]s|por otro lado|en este sentido|de esta manera|por lo tanto|sin embargo|no obstante|finalmente|en conclusi[oó]n)\b"


def revisar(ruta):
    texto = leer(ruta)
    palabras = len(re.findall(r"[^\W_]+", texto))
    print("=" * 64)
    print(f"Revisión de estilo y norma · {palabras} palabras")
    hallazgos = 0
    for patron, nota in REVISION:
        for m in re.finditer(patron, texto, flags=re.I):
            ini = max(0, m.start() - 40)
            ctx = " ".join(texto[ini:m.end() + 30].split())
            print(f"  · {nota}\n      …{ctx}…")
            hallazgos += 1
    con = re.findall(CONECTORES, texto, flags=re.I)
    if palabras and len(con) / max(palabras, 1) * 300 > 4:
        print(f"  · muchos conectores de manual ({len(con)} en {palabras} palabras): varía o quítalos donde la relación ya es clara")
        hallazgos += 1
    no_solo = len(re.findall(r"\bno s[oó]lo\b", texto, flags=re.I))
    if no_solo >= 2:
        print(f"  · «no solo… sino…» aparece {no_solo} veces: rastro típico de IA, deja uno como máximo")
        hallazgos += 1
    for k, par in enumerate([p for p in re.split(r"\n\s*\n", texto) if p.strip()], 1):
        if par.count("—") > 1:
            print(f"  · párrafo {k}: {par.count('—')} rayas; en texto académico usa comas, paréntesis o punto")
            hallazgos += 1
        oraciones = [o for o in re.split(r"(?<=[\.\?!])\s+", par.strip()) if len(o.split()) > 2]
        for o in oraciones:
            n_de = len(re.findall(r"\bdel?\b", o, flags=re.I))
            if n_de >= 5 and n_de / len(o.split()) >= 0.22:
                print(f"  · párrafo {k}: oración con muchos «de» (nominalización excesiva); pasa algún sustantivo a verbo\n"
                      f"      …{' '.join(o.split()[:14])}…")
                hallazgos += 1
        inicios = Counter(" ".join(quitar_tildes(re.sub(r"[^\w\s]", "", o)).split()[:2]) for o in oraciones)
        repetidos = [w for w, n in inicios.items() if n >= 3]
        if repetidos:
            print(f"  · párrafo {k}: oraciones que empiezan igual 3+ veces («{'», «'.join(repetidos)}»); varía cómo empiezan")
            hallazgos += 1
        citas = Counter(re.findall(r"\([^()]*\b(?:1[89]|20)\d{2}[a-z]?\b[^()]*\)", par))
        for cita, n in citas.items():
            if n >= 3:
                print(f"  · párrafo {k}: la cita {cita} se repite {n} veces; en APA 7, una paráfrasis larga de una sola fuente se cita una vez al inicio del párrafo")
                hallazgos += 1
        if len(oraciones) >= 4:
            largos = [len(o.split()) for o in oraciones]
            media = sum(largos) / len(largos)
            desv = (sum((x - media) ** 2 for x in largos) / len(largos)) ** 0.5
            if media and desv / media < 0.25:
                print(f"  · párrafo {k}: oraciones de largo muy parejo ({', '.join(map(str, largos))} palabras); alterna largas y cortas")
                hallazgos += 1
    print(f"\n{hallazgos} observación(es)." if hallazgos else "Sin observaciones.")
    print("=" * 64)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Mide coincidencias literales entre una reescritura y sus fuentes.")
    ap.add_argument("--nuevo", help="texto reescrito")
    ap.add_argument("--fuente", action="append", default=[], help="texto original o fuente (se puede repetir)")
    ap.add_argument("--min", type=int, default=5, help="largo mínimo de tramo en palabras (por defecto 5)")
    ap.add_argument("--proteger", help="archivo con términos que no se pueden cambiar, uno por línea")
    ap.add_argument("--incluir-comillas", action="store_true", help="contar también el texto entre comillas")
    ap.add_argument("--incluir-bibliografia", action="store_true", help="contar también la lista de referencias")
    ap.add_argument("--json", action="store_true", help="salida en JSON")
    ap.add_argument("--revisar", help="solo revisar muletillas, rastros de IA y norma de este archivo")
    ARGS = ap.parse_args()
    if ARGS.revisar:
        revisar(ARGS.revisar)
        sys.exit(0)
    if not ARGS.nuevo or not ARGS.fuente:
        ap.error("usa --nuevo y al menos un --fuente (o --revisar)")
    res = analizar(ARGS)
    if ARGS.json:
        print(json.dumps(res, ensure_ascii=False, indent=2))
    else:
        imprimir(res)
```