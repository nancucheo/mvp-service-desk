---
status: Aceptada
date: 2026-12-16
decision-makers: JP
---

# ADR-005 · El dashboard cuenta abiertas, tomadas y sin tomar, y mide la demora desde la creación hasta la confirmación

Área: Producto · Autor: JP (asistido por Claude Code:claude-opus-5-5) · Origen: MVP01 v1 · D-17 (Journeys), D-20 y D-21 (Revisión) · Registrada: 2026-12-16 19:14 (Chile) · Se basa en: [INV-003 §2](../research/INV-003-maquina-de-estados-como-aplicarla.md) · Relacionadas: ADR-001, ADR-002, ADR-003, ADR-004

## Contexto y problema

El dolor principal está en la jefa de soporte: no sabe cuántas solicitudes hay abiertas, quién las tiene
ni cuánto demoran (MVP01 v1 · J-05 pasos 2 y 3). El dashboard (ADR-001) tiene que responder eso con
definiciones fijas, incluida una regla de demora que funcione con rechazos, soltadas y reasignaciones.

## Opciones consideradas

| Opción | Por qué se descartó |
|---|---|
| Demora hasta la primera resolución, o hasta la última | No es la demora que vive el solicitante: termina cuando confirma que quedó resuelto, no cuando el agente dice que lo resolvió |
| Excluir el tiempo en Esperando confirmación ([INV-003 §2](../research/INV-003-maquina-de-estados-como-aplicarla.md)) | JP lo incluye en la demora total |
| Horario hábil | Va con SLA, que está descartado (ADR-001) |
| Otras definiciones de abierta, tomada y sin tomar | No se discutieron |

## Resultado de la decisión

El dashboard responde:

- **Abiertas:** todo ticket no final (Abierto, En progreso, Esperando confirmación), contado por estado.
- **Tomadas:** no finales con responsable, contadas por agente.
- **Sin tomar:** no finales sin responsable.
- **Demora:** desde la creación hasta el evento confirmar, solo para tickets Cerrados. Se muestran la
  mediana y el promedio, lado a lado.
- Desde cada número se llega a la lista de tickets detrás.

Regla completa de la demora: los Cancelados no cuentan para la demora, pero sí para el volumen; los no
cerrados se ven como pendientes en los conteos. Rechazar o soltar no reinicia nada: el ticket cuenta una
vez, con todos sus tramos. Reasignar no afecta el tiempo. El tiempo en Esperando confirmación entra.
Reloj corrido 24/7.

### Consecuencias

- ✅ Las cifras responden directo las preguntas del contexto.
- ⚠️ Un ticket que espera la confirmación del solicitante sube la demora aunque el agente ya terminó.
- ⚠️ La demora solo existe para tickets Cerrados: lo que sigue abierto no la afecta hasta cerrarse.

### Reglas para agentes (confirmación)

- Cuenta como abierta exactamente un ticket en Abierto, En progreso o Esperando confirmación.
- Cuenta como tomada una abierta con responsable, y como sin tomar una abierta sin responsable.
- Calcula la demora desde los eventos de ADR-004: hora del evento confirmar menos hora de creación, solo
  en tickets Cerrados, en tiempo corrido, sin pausas ni reinicios.
- Muestra la mediana y el promedio de la demora juntos.
- No muestres metas, semáforos ni cumplimiento: no hay SLA (ADR-001).
