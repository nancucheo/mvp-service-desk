---
status: Aceptada
date: 2026-12-16
decision-makers: JP
---

# ADR-001 · Los opcionales son el dashboard de métricas y la reasignación; se descartan los otros seis y la prioridad

Área: Producto · Autor: JP (asistido por Claude Code:claude-opus-5-5) · Origen: MVP01 v1 · D-01 a D-06 (Kick-off) y D-09 (Es / No es / Hace / No hace); [enunciado · Supuestos «Opcionales»](../ejercicio_tecnico.md) · Registrada: 2026-12-16 19:14 (Chile) · Relacionadas: ADR-003, ADR-005

## Contexto y problema

El enunciado permite a lo más dos opcionales y pide explicar cuáles se descartan y por qué. El problema
del contexto es que nadie sabe cuántas solicitudes hay abiertas, cuánto demoran ni quién las tiene. Hay
que elegir los opcionales que atacan ese problema y dejar fuera el resto, incluida la prioridad del
ticket, que no es un opcional del enunciado pero es lo primero que se pide en una mesa de ayuda.

## Opciones consideradas

| Opción | Por qué se descartó |
|---|---|
| SLA por prioridad (D-01) | Hoy el problema es saber cuántas hay y cuánto demoran; fijar metas viene después de medir |
| Comentarios en el ticket (D-02) | El problema no es el historial de la conversación sino quién tiene el ticket; la reasignación aporta más |
| Adjuntos (D-03) | Mismo criterio que los comentarios |
| Notificaciones (D-04) | Cumplen una función posterior («avísame cuando cambie»); hoy falta un paso antes |
| Búsqueda y filtros (D-05) | El acceso desde el dashboard a los tickets cubre la necesidad de ver el detalle |
| Categorización automática (D-06) | Se necesitan datos antes de automatizar: el solicitante ya elige la categoría y hoy no se sabe cuántos tickets se clasifican mal. Hacerlo bien con IA exige además un set de evaluación y un plan de respaldo que no caben en el tiempo del ejercicio |
| Prioridad del ticket, impacto × urgencia (D-09; [INV-001 §2](../research/INV-001-benchmark-itsm-estados-campos-categorias.md)) | La prioridad hoy es entender cuántos tickets realmente hay y cuántos están tomados; la prioridad del ticket es un segundo paso, después de saber cuántos existen. Además, sin SLA no dispara nada |

## Resultado de la decisión

Se eligen dos opcionales que atacan directo las preguntas del contexto:

- **Dashboard de métricas:** cuántas abiertas y cuánto demoran, con acceso a los tickets detrás de cada
  número (detalle en ADR-005).
- **Reasignación:** quién tiene cada ticket, porque el responsable cambia con frecuencia (detalle en
  ADR-003).

### Consecuencias

- ✅ El alcance opcional se concentra en el problema declarado del contexto.
- ⚠️ Sin comentarios, el único texto libre después de crear el ticket es la nota de resolución y el
  motivo de rechazo o cancelación (ADR-003).
- ⚠️ Sin búsqueda ni filtros, la cola se recorre ordenada por estado y antigüedad (MVP01 v1 · D-18).

### Reglas para agentes (confirmación)

- No implementes SLA, comentarios, adjuntos, notificaciones, búsqueda de texto libre, filtros ni
  categorización automática.
- No agregues un campo de prioridad, urgencia ni impacto al ticket.
- Para sumar un opcional, propone primero un ADR que reemplace a este.
