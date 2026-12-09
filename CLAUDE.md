@AGENTS.md

> Esta sección aplica **solo si eres Claude Code**. En Codex, ChatGPT o Claude.ai sigue únicamente AGENTS.md
> (jurado rol por rol, preguntas en el chat).

## Notas para Claude Code
- **Modelo**: `.claude/settings.json` fija `"model": "opus"` (el Opus más reciente) con esfuerzo `xhigh`; los 23 subagentes de
  `.claude/agents/` usan `model: opus` y `effort: high`. Si la sesión arrancó con otro modelo, cámbialo con `/model opus`.
- **Jerarquía y aprobaciones**: tú (sesión principal) eres el coordinador y el único que habla con el estudiante. Los
  subagentes no pueden preguntar al usuario: te devuelven el bloque «PROPUESTAS QUE REQUIEREN APROBACIÓN». Tú preguntas
  con la herramienta AskUserQuestion (máximo 3 decisiones por vez, opción recomendada primero, con el impacto en otras
  secciones), esperas la respuesta y recién entonces encargas aplicar los cambios (`contexto/06_protocolo_aprobacion.md`).
- **Jurado simulado**: lanza `jurado-presidente`, `jurado-especialista`, `jurado-metodologo`, `revisor-formato-uni` y
  `revisor-citas-y-fuentes` **en paralelo** y consolida según `skills/tesis-uni-jurado/SKILL.md`.
- **Tesis avanzada**: ruta `e17-mejora-tesis-avanzada`. Para diagnosticar puedes lanzar en paralelo el jurado y los
  agentes de etapa en modo revisar; los cambios se aplican de uno en uno y solo los aprobados.
- Los skills están en `.claude/skills/` (copia de `skills/`). El MCP `paper-search` (opcional) está en `.mcp.json`; necesita `uv`
  y la variable `PAPER_SEARCH_MCP_UNPAYWALL_EMAIL` con el correo del propio usuario.
- Si editas `agentes/`, `jurado/`, `skills/` o `contexto/`, vuelve a correr `python3 herramientas/sincronizar_plataformas.py`.
