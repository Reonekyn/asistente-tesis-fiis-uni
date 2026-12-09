# Asistente de tesis FIIS-UNI

Kit de agentes, skills, herramientas y contexto para **hacer y revisar Tesis y Trabajos de Suficiencia Profesional (TSP)
de Ingeniería Industrial en la FIIS de la UNI**, pensado para los trabajos que asesora la profesora **Gloria Esther
Valdivia Camacho**. Funciona en **ChatGPT, Codex, Claude Code y Claude.ai**.

- **18 agentes, uno por etapa**: tema, problema, objetivos e hipótesis, antecedentes, marco teórico, metodología, plan,
  capítulo III, capítulo IV, conclusiones, preliminares, formato, originalidad, trámite, sustentación, la ruta TSP y la ruta
  **mejora de tesis avanzada**, más un coordinador.
- **Sirve para tesis ya avanzadas**: lee el borrador completo (Word o PDF), lo diagnostica (jurado simulado, matriz,
  consistencia de cifras, relación con el plan inscrito, rúbrica de 20 criterios), arma un plan de mejora priorizado y lo
  aplica sección por sección hasta la meta «casi perfecta».
- **Pregunta antes de cada cambio sustancial**: título, problema, objetivos, hipótesis, variables, metodología, muestra,
  conclusiones… se proponen con opciones, impacto y recomendación, y solo se aplican con tu aprobación. Funciona igual en
  toda la jerarquía: los subagentes proponen y el coordinador pregunta. Todo queda registrado en `tesis/CAMBIOS.md`.
- **Modelos más capaces, ya configurados**: en Claude, el Opus más reciente (`.claude/settings.json` y subagentes); en
  Codex, **GPT-6.2 Sol** con razonamiento alto (`.codex/config.toml`); en ChatGPT, Sol (disponible en ChatGPT Work).
- **Jurado simulado de 5 revisores**: presidente, especialista, metodólogo, formato y citas, con informe de observaciones,
  dictamen simulado y preguntas de sustentación.
- **11 skills**: asistente, jurado, matriz de consistencia, antecedentes, formato, búsqueda de papers, revisión de
  literatura, revisión sistemática PRISMA, verificación de citas, paráfrasis honesta y estilo.
- **Toda la normativa, completa**: los documentos originales (PDF y Word) de la UNI (RR 3549-2024, RR 1439-2023, códigos
  de ética, propiedad intelectual, Estatuto, Política de Investigación), de la FIIS, del repositorio, plantillas y
  subvenciones, y la normativa nacional (Ley Universitaria 30220, Reglamento RENATI de SUNEDU, Ley 30035 y su reglamento,
  directiva y Guía ALICIA de CONCYTEC, vocabulario OCDE). Además, **el texto de cada documento** en `textos/` (con OCR en los escaneados).
- **Contexto real**: resúmenes con artículos citados, estructura de la tesis FIIS, 66 trabajos asesorados por la profesora
  y 151 tesis de Industrial 2015-2025.
- **Herramientas** (Python 3, sin instalar nada): búsqueda en el repositorio UNI y en ALICIA (todo el Perú) y un
  **revisor automático de formato** para archivos Word.

> Es una herramienta de apoyo. El estudiante es el autor y responde por su trabajo (declaraciones juradas, RR 3549-2024
> art. 33 y Disp. Compl. Segunda). El jurado es simulado: no reemplaza a la asesora ni al jurado designado.

---

## Inicio rápido

### ChatGPT (Proyecto o GPT personalizado)
1. Descarga el repositorio (botón **Code → Download ZIP**) y descomprímelo.
2. **Proyecto de ChatGPT**: crea un proyecto, pega el contenido de `chatgpt/instrucciones.md` en *Instrucciones* y sube
   los 19 archivos de `chatgpt/conocimiento/` (incluyen el texto completo de toda la normativa). Usa **GPT-6.2 Sol**
   (en ChatGPT Work) con razonamiento alto; si tu plan no lo tiene, el modelo más avanzado del selector.
   **GPT personalizado**: *Crear GPT → Configurar*: pega `chatgpt/instrucciones.md` en *Instrucciones*, sube los archivos de
   `chatgpt/conocimiento/` en *Conocimiento* y activa **Búsqueda web** e **Intérprete de código**.
3. Escribe: «Soy tesista de Industrial, quiero empezar mi tesis» o «Revisa este capítulo como jurado» (adjunta el Word).

### Codex (CLI o app)
```bash
git clone <url-de-este-repo> kit-tesis-uni && cd kit-tesis-uni && codex
```
Codex lee `AGENTS.md` automáticamente y desde ahí usa los agentes de `agentes/`, el jurado de `jurado/` y los skills de `skills/`.
`.codex/config.toml` ya fija **GPT-6.2 Sol** (`gpt-6.2-sol`) con razonamiento `high`; Codex lo carga cuando marcas el proyecto
como de confianza. Si tu cuenta no tiene ese modelo, elige Sol con `/model`.
Ejemplo: «Usa el coordinador y dime en qué etapa estoy; mis avances están en tesis/».

Buscador de papers opcional (MCP) en `~/.codex/config.toml`:
```toml
[mcp_servers.paper-search]
command = "uv"
args = ["run", "--quiet", "--with", "paper-search-mcp", "--with", "mcp<2", "python", "/RUTA/kit-tesis-uni/herramientas/paper-search-noscihub.py"]
env = { PAPER_SEARCH_MCP_UNPAYWALL_EMAIL = "tu-correo@ejemplo.com" }
```

### Claude Code
```bash
git clone <url-de-este-repo> kit-tesis-uni && cd kit-tesis-uni && claude
```
Claude lee `CLAUDE.md` (que importa `AGENTS.md`), usa Opus (más reciente) según `.claude/settings.json`, tiene los 23
subagentes en `.claude/agents/` (todos con `model: opus`) y los skills en `.claude/skills/`.
Para el MCP de papers define antes `export PAPER_SEARCH_MCP_UNPAYWALL_EMAIL=tu-correo@ejemplo.com` (usa `.mcp.json`; requiere `uv`).
Ejemplo: «Corre el jurado simulado sobre tesis/plan_de_tesis.docx».

### Claude.ai (Proyecto)
Crea un proyecto, pega `chatgpt/instrucciones.md` en las instrucciones del proyecto y sube `chatgpt/conocimiento/`.
También puedes subir cada carpeta de `skills/` (comprimida en .zip) como skill personalizado si tu plan lo permite.

---

## Cómo se usa (flujo)

| Quién | Pide | Qué pasa |
|---|---|---|
| Tesista | «Ya tengo mi tesis avanzada, ayúdame a mejorarla» + archivo | Ruta de mejora: diagnóstico, plan priorizado, decisiones con tu aprobación, verificación hasta «casi perfecta» |
| Tesista | «Quiero empezar» | El **coordinador** pregunta modalidad, tema y avances, crea `tesis/ESTADO.md` y lo deriva a la etapa |
| Tesista | «/etapa 3» o «ayúdame con la matriz de consistencia» | El agente de la etapa redacta o revisa con su checklist |
| Tesista | «Busca antecedentes de Lean en almacenes» | Busca en el repositorio UNI, ALICIA y bases de papers, y arma fichas verificadas |
| Tesista o asesora | «Revisa como jurado» + archivo | 5 revisores independientes → informe de observaciones con fundamento, dictamen simulado y preguntas |
| Tesista | «Revisa el formato» + .docx | `revisar_formato_docx.py` + revisión manual según RR 1439-2023 |
| Tesista | «Prepárame para la sustentación» | Guion de 40 min, banco de preguntas por miembro y simulacro |

Herramientas desde la terminal:
```bash
python3 herramientas/repositorio_uni.py buscar "lean manufacturing" --desde 2018 --programa "Ingeniería Industrial"
python3 herramientas/repositorio_uni.py asesor "Valdivia Camacho, Gloria Esther"
python3 herramientas/alicia.py "gestión de inventarios" --limite 30 --csv antecedentes.csv
python3 herramientas/revisar_formato_docx.py mi_tesis.docx
python3 herramientas/extraer_texto.py mi_tesis.docx      # para que el agente lea el borrador completo
```

**Lo que no está en el repo**: los formatos y costos vigentes propios de la FIIS se confirman en su Oficina de Grados y
Títulos. De los 66 trabajos asesorados por la profesora Valdivia, solo 3 son de acceso abierto (incluidos); los otros 63
están restringidos en el repositorio y solo se leen en físico en la Biblioteca Central.

## Estructura del repositorio

```
AGENTS.md            instrucciones maestras (Codex, ChatGPT; Claude vía CLAUDE.md)
.codex/config.toml   modelo de Codex: GPT-6.2 Sol, razonamiento alto
agentes/             18 agentes: coordinador + una etapa por archivo + ruta TSP + mejora de tesis avanzada
jurado/              5 revisores del jurado simulado
skills/              11 skills (formato SKILL.md)
contexto/            normativa con artículos, formato, estructura, perfil de la asesora, líneas, texto OCR de reglamentos
plantillas/          estado de la tesis, matriz de consistencia, operacionalización, ficha de antecedente, informe del jurado, rúbrica de calidad
herramientas/        repositorio_uni.py, alicia.py, revisar_formato_docx.py, extraer_texto.py, generar_textos.py, paper-search-noscihub.py, sincronizar_plataformas.py
documentos_uni/      documentos originales completos: UNI, FIIS, repositorio, plantillas, subvenciones, otras facultades y normativa nacional
textos/              el texto de cada documento (índice en textos/INDICE.md)
datos/               trabajos asesorados por la profesora (+3 PDF abiertos) e inventario de 151 tesis de Industrial 2015-2025
tesis/               carpeta de trabajo del tesista (no se sube a GitHub)
chatgpt/             instrucciones y paquete de conocimiento para ChatGPT / Claude.ai (generado)
.claude/             subagentes y skills para Claude Code (generado)
```

## Mantenimiento
Edita solo las fuentes (`agentes/`, `jurado/`, `skills/`, `contexto/`, `plantillas/`, `AGENTS.md`) y luego corre:
```bash
python3 herramientas/sincronizar_plataformas.py
```
Eso regenera `.claude/` y `chatgpt/conocimiento/`. Si cambia el reglamento, actualiza `contexto/01_normativa_uni.md`.

Fuentes y licencias: ver `AVISOS.md`.
