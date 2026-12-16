---
status: Aceptada
date: 2026-12-16
decision-makers: JP
---

# ADR-003 · Máquina de estados del ticket: cinco estados, un solo workflow, responsable separado del estado

Área: Producto · Autor: JP (asistido por Claude Code:claude-opus-5-5) · Origen: MVP01 v1 · D-13, D-14 y D-15 (Journeys) · Registrada: 2026-12-16 19:14 (Chile) · Se basa en: [INV-001 §1 y §4](../research/INV-001-benchmark-itsm-estados-campos-categorias.md), [INV-003 §1](../research/INV-003-maquina-de-estados-como-aplicarla.md) · Relacionadas: ADR-001, ADR-002, ADR-004, ADR-ST-011

## Contexto y problema

El agente toma tickets y cambia su estado, y el enunciado pide explicar qué estados hay y por qué. Hay
que fijar los estados, las acciones que los mueven, quién puede ejecutarlas y cómo se relacionan el estado
y el responsable, sabiendo que la v1 cubre incidentes y solicitudes, no tiene SLA ni comentarios, y que la
descripción basta para resolver.

## Opciones consideradas

| Opción | Por qué se descartó |
|---|---|
| Cierre directo por el agente, sin confirmación del solicitante | Sin la confirmación, «resuelto» lo declara solo el agente, y como no hay comentarios, rechazar es el único canal de vuelta del solicitante |
| Estado «Esperando información del solicitante» | Por el supuesto de que la descripción basta, y porque sin comentarios no hay cómo pedirla |
| Estados «Nuevo» o «Asignado» | El responsable es un campo aparte del estado |
| Estado «Reabierto» | Rechazar es una acción que vuelve a En progreso; no necesita estado propio |
| Pending / On-hold | Sirven para pausar un SLA, y SLA está descartado (ADR-001) |
| Un workflow por tipo ITIL | Más costo sin beneficio en la v1; es la primera respuesta para escalar a 5 áreas |
| Cierre automático tras N días y cancelación por el solicitante ([INV-003 §3](../research/INV-003-maquina-de-estados-como-aplicarla.md)) | Quedaron fuera; no se discutieron más |
| Abierto siempre sin responsable y reasignar solo en En progreso | JP la ajustó: estado y responsable son dimensiones separadas |
| Reasignan el agente (sus tickets) y la jefatura (cualquiera) (MVP01 v1 · D-11) | Reemplazada al eliminar el perfil de jefatura (ADR-002) |

## Resultado de la decisión

Un solo workflow para incidentes y solicitudes, con cinco estados. Es el patrón común de las herramientas
revisadas: abierto → resuelto → confirmado → cerrado, más cancelado (INV-001 §1).

| Estado | Significado | Responsable |
|---|---|---|
| Abierto | Nadie lo empezó | Opcional (nadie lo tomó, o se asignó a alguien que aún no empieza) |
| En progreso | Un agente lo está atendiendo | Obligatorio |
| Esperando confirmación | El agente lo resolvió; le toca al solicitante | Obligatorio |
| Cerrado (final) | El solicitante confirmó | Se conserva el último |
| Cancelado (final) | No se atenderá, con motivo | Se conserva el último |

| Acción | Quién | De → a | Exige / efecto |
|---|---|---|---|
| Crear | Solicitante | — → Abierto | Título, descripción, categoría |
| Tomar | Cualquier agente | Abierto → En progreso | Queda como responsable |
| Reasignar | Cualquier agente | Abierto, En progreso o Esperando confirmación → mismo estado | Agente destino; cambia solo el responsable |
| Soltar | Cualquier agente | En progreso → Abierto | Responsable vacío |
| Resolver | Cualquier agente | En progreso → Esperando confirmación | Nota de resolución; si no es el responsable, primero se reasigna a él (evento de reasignación y luego de resolución) |
| Confirmar | Solo el solicitante del ticket | Esperando confirmación → Cerrado | — |
| Rechazar | Solo el solicitante del ticket | Esperando confirmación → En progreso | Motivo |
| Cancelar | Cualquier agente | Abierto o En progreso → Cancelado | Motivo |

Cualquier agente ejecuta las acciones de agente sobre cualquier ticket no final, sea o no su responsable,
para que la jefa (perfil agente, ADR-002) pueda redistribuir la carga. Cerrado y Cancelado son finales:
si el problema vuelve, se crea un ticket nuevo.

### Consecuencias

- ✅ El responsable final dice quién resolvió el ticket, aunque lo resuelva otro agente.
- ✅ El rechazo da al solicitante un canal de vuelta sin comentarios.
- ⚠️ Escalar a otras áreas con flujos distintos exige un workflow por tipo, que hoy no existe.
- ⚠️ No hay control por responsable: cualquier agente puede actuar sobre el ticket de otro.

### Reglas para agentes (confirmación)

- Los estados son exactamente Abierto, En progreso, Esperando confirmación, Cerrado y Cancelado, para
  todos los tipos y categorías.
- El backend rechaza toda transición que no esté en la tabla de acciones, y toda acción sobre un ticket
  Cerrado o Cancelado.
- En progreso y Esperando confirmación siempre tienen responsable; Soltar lo deja vacío; Reasignar no
  cambia el estado.
- Confirmar y Rechazar solo los ejecuta el solicitante que creó el ticket; las demás acciones de agente
  las ejecuta cualquier agente.
- Si resuelve un agente que no es el responsable, se registra primero la reasignación y después la
  resolución.
- Cada regla de quién puede ejecutar qué acción tiene su fila en `tests/seguridad/matriz-permisos.yaml`
  (ADR-ST-011).
