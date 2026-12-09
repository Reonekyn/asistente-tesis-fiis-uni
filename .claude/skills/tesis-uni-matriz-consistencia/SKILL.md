---
name: tesis-uni-matriz-consistencia
description: Construye o audita la matriz de consistencia y el cuadro de operacionalización de variables de un plan de tesis o tesis (problema, objetivos, hipótesis, variables, dimensiones, indicadores, metodología) y señala cada ruptura de coherencia.
---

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
