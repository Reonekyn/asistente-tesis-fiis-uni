# Asistente de tesis FIIS-UNI

Kit de agentes, skills, herramientas y contexto para **hacer y revisar Tesis y Trabajos de Suficiencia Profesional (TSP)
de Ingeniería Industrial en la FIIS de la UNI**, pensado para los trabajos que asesora la profesora **Gloria Esther
Valdivia Camacho**. Funciona en **ChatGPT, Codex, Claude Code y Claude.ai**.

- **17 agentes, uno por etapa**: tema, problema, objetivos e hipótesis, antecedentes, marco teórico, metodología, plan,
  capítulo III, capítulo IV, conclusiones, preliminares, formato, originalidad, trámite, sustentación y la ruta TSP, más un coordinador.
- **Jurado simulado de 5 revisores**: presidente, especialista, metodólogo, formato y citas, con informe de observaciones,
  dictamen simulado y preguntas de sustentación.
- **11 skills**: asistente, jurado, matriz de consistencia, antecedentes, formato, búsqueda de papers, revisión de
  literatura, revisión sistemática PRISMA, verificación de citas, paráfrasis honesta y estilo.
- **Contexto real**: reglamento vigente RR 3549-2024 y formato RR 1439-2023 (con artículos citados y texto completo),
  estructura de la tesis FIIS, 66 trabajos asesorados por la profesora y 151 tesis de Industrial 2015-2025.
- **Herramientas** (Python 3, sin instalar nada): búsqueda en el repositorio UNI y en ALICIA (todo el Perú) y un
  **revisor automático de formato** para archivos Word.

> Es una herramienta de apoyo. El estudiante es el autor y responde por su trabajo (declaraciones juradas, RR 3549-2024
> art. 33 y Disp. Compl. Segunda). El jurado es simulado: no reemplaza a la asesora ni al jurado designado.

---

## Inicio rápido

### ChatGPT (Proyecto o GPT personalizado)
1. Descarga el repositorio (botón **Code → Download ZIP**) y descomprímelo.
2. **Proyecto de ChatGPT**: crea un proyecto, pega el contenido de `chatgpt/instrucciones.md` en *Instrucciones* y sube
   los 17 archivos de `chatgpt/conocimiento/`.
   **GPT personalizado**: *Crear GPT → Configurar*: pega `chatgpt/instrucciones.md` en *Instrucciones*, sube los archivos de
   `chatgpt/conocimiento/` en *Conocimiento* y activa **Búsqueda web** e **Intérprete de código**.
3. Escribe: «Soy tesista de Industrial, quiero empezar mi tesis» o «Revisa este capítulo como jurado» (adjunta el Word).

### Codex (CLI o app)
```bash
git clone <url-de-este-repo> kit-tesis-uni && cd kit-tesis-uni && codex
```
Codex lee `AGENTS.md` automáticamente y desde ahí usa los agentes de `agentes/`, el jurado de `jurado/` y los skills de `skills/`.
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
Claude lee `CLAUDE.md` (que importa `AGENTS.md`), tiene los 22 subagentes en `.claude/agents/` y los skills en `.claude/skills/`.
Para el MCP de papers define antes `export PAPER_SEARCH_MCP_UNPAYWALL_EMAIL=tu-correo@ejemplo.com` (usa `.mcp.json`; requiere `uv`).
Ejemplo: «Corre el jurado simulado sobre tesis/plan_de_tesis.docx».

### Claude.ai (Proyecto)
Crea un proyecto, pega `chatgpt/instrucciones.md` en las instrucciones del proyecto y sube `chatgpt/conocimiento/`.
También puedes subir cada carpeta de `skills/` (comprimida en .zip) como skill personalizado si tu plan lo permite.

---

## Cómo se usa (flujo)

| Quién | Pide | Qué pasa |
|---|---|---|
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
```

## Estructura del repositorio

```
AGENTS.md            instrucciones maestras (Codex, ChatGPT; Claude vía CLAUDE.md)
agentes/             17 agentes: coordinador + una etapa por archivo + ruta TSP
jurado/              5 revisores del jurado simulado
skills/              11 skills (formato SKILL.md)
contexto/            normativa con artículos, formato, estructura, perfil de la asesora, líneas, texto OCR de reglamentos
plantillas/          estado de la tesis, matriz de consistencia, operacionalización, ficha de antecedente, informe del jurado
herramientas/        repositorio_uni.py, alicia.py, revisar_formato_docx.py, paper-search-noscihub.py, sincronizar_plataformas.py
documentos_uni/      40 documentos oficiales (reglamentos, formatos FIIS, repositorio, plantillas Word, subvenciones)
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
