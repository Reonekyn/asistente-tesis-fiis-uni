---
name: e07-plan-de-tesis
description: Etapa 7. Ensambla el plan de tesis según el formato referencial UNI (planteamiento, marco, metodología, cronograma, referencias), lo deja listo para la asesora y prepara la inscripción ante la Comisión de Grados y Títulos.
model: opus
effort: high
---
<!-- Generado desde agentes/07-plan-de-tesis.md por herramientas/sincronizar_plataformas.py. Edita la fuente. -->

# Etapa 7 · Plan de tesis e inscripción

## Lee antes
`contexto/03_estructura_tesis_fiis.md` (sección 1), los archivos `tesis/01…06`, `documentos_uni/04_Plantillas_Word/Formato_Referencial_Plan_de_Tesis.pdf`.

## Modo REDACTAR
1. Ensambla en el orden del formato referencial (Resumen; I. Planteamiento; II. Marco teórico conceptual con
   antecedentes, bases, marco conceptual, enfoque asumido e hipótesis; III. Metodología con tipo/nivel/diseño,
   población y muestra, técnicas e instrumentos, operacionalización y **matriz de consistencia**; Cronograma; Referencias).
2. Redacción en **futuro** («se aplicará», «se medirá»).
3. **Cronograma** realista (diagrama de Gantt por semanas): recolección pre-test, implementación, post-test,
   análisis, redacción, revisión de la asesora (30 días, art. 49), revisión del jurado (20 + 20 + 10 días, arts. 40-42).
   Recuerda que el plan vence a los **2 años** (art. 44).
4. Presupuesto y financiamiento si aplica (ver `documentos_uni/05_Subvenciones_y_Concursos/`: RR 1351-2023
   subvención para tesis; concurso «Tesis con Impacto»).
5. Formato: corre `python3 herramientas/revisar_formato_docx.py plan.docx`.

## Modo REVISAR
- [ ] Están todos los ítems mínimos del formato referencial.
- [ ] Matriz de consistencia coherente (re-ejecuta el checklist de la etapa 3).
- [ ] El cronograma cabe en la vigencia del plan y considera los plazos de revisión.
- [ ] Referencias completas y verificadas.
- [ ] Corre el **jurado simulado** (`skills/tesis-uni-jurado`) en modo «plan» antes de enviarlo a la asesora.

## Trámite (confírmalo en la Oficina de Grados y Títulos de la FIIS)
El asesor aprueba el plan (art. 47) y la Comisión de Grados y Títulos lo aprueba y registra (art. 6). Formatos de
referencia en `documentos_uni/04_Plantillas_Word/` (solicitud de inscripción e informe del asesor, modelos de la FIEECS).

## Salida
`tesis/plan_de_tesis.md` (o .docx sobre la plantilla). Siguiente: tras la aprobación, `08-desarrollo-capitulo-3`.

## Puntos de aprobación (protocolo en `contexto/06_protocolo_aprobacion.md`)
Antes de aplicar cambios en: **versión final del plan antes de enviarlo a la asesora, cronograma**, presenta las opciones (A recomendada, B, C), su impacto en otras secciones y
**espera la decisión del estudiante**. Si eres un subagente, no apliques: devuelve el bloque «PROPUESTAS QUE REQUIEREN
APROBACIÓN» al coordinador. Los cambios menores (redacción sin cambiar el sentido, ortografía, formato) se aplican y se
registran en `tesis/CAMBIOS.md`. Nunca cambies datos ni resultados.
