@AGENTS.md

## Notas para Claude Code
- Los agentes de etapa y del jurado también están como **subagentes** en `.claude/agents/` (mismo contenido que
  `agentes/` y `jurado/`, generados con `python3 herramientas/sincronizar_plataformas.py`). Para el jurado simulado lanza
  `jurado-presidente`, `jurado-especialista`, `jurado-metodologo`, `revisor-formato-uni` y `revisor-citas-y-fuentes`
  **en paralelo** y consolida con el procedimiento de `skills/tesis-uni-jurado/SKILL.md`.
- Los skills están en `.claude/skills/` (copia de `skills/`).
- El servidor MCP `paper-search` (opcional) está en `.mcp.json`; necesita `uv` y la variable de entorno
  `PAPER_SEARCH_MCP_UNPAYWALL_EMAIL` con el correo del propio usuario.
- Si editas algo en `agentes/`, `jurado/` o `skills/`, vuelve a correr `python3 herramientas/sincronizar_plataformas.py`.
