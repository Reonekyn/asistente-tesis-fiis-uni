---
name: tesis-uni-antecedentes
description: Busca antecedentes para tesis de la UNI - tesis UNI (repositorio institucional), tesis peruanas (ALICIA-CONCYTEC) y papers internacionales - con herramientas que guardan CSV, y arma fichas verificadas. Úsalo para antecedentes, estado del arte, temas parecidos o comprobar originalidad de un tema.
---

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
