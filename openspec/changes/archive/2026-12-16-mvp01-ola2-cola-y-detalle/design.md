# Design

## Context

La ola 1 ya dejó las tablas `usuario`, `categoria`, `ticket` y `evento_ticket` con sus índices
(`ix_ticket__estado_creado_en`, `ix_evento_ticket__ticket_id_id`) en D1, más los módulos `identidad` y
`tickets` y la sesión por cookie (ADR-006, ADR-007, ADR-008, ADR-009). Esta ola agrega únicamente
operaciones de lectura sobre el esquema existente, sin nuevas migraciones.

## Decisions

### 1. Permisos de lectura en `tickets/dominio/permisos.py`
- `puede_ver_cola(perfil: str) -> bool`: solo `perfil == "agente"`.
- `puede_ver_ticket(perfil: str, usuario_id: str, solicitante_id: str) -> bool`: `True` si es agente o si
  `usuario_id == solicitante_id`.
- Cuando un solicitante pide un ticket que no le pertenece, la ruta responde **404** (no 403) para no
  filtrar la existencia de IDs ajenos (ADR-ST-010).

### 2. Contrato de la API (ola 2)
| Método y ruta | Sesión | Respuesta |
|---|---|---|
| `GET /api/tickets` | Agente | 200 `[Ticket]` ordenado por estado (`abierto`, `en_progreso`, `esperando_confirmacion`, `cerrado`, `cancelado`) y `creado_en ASC, id ASC`; 401; 403 solicitante |
| `GET /api/tickets/{ticket_id}` | Sí | 200 `TicketDetalle` (campos de `Ticket` + `categoria_nombre` + `eventos: [EventoTicketSalida]`); 401; 404 inexistente o de otro solicitante |

- Para respetar ADR-007 (sin JOIN con `usuario`), `tickets/rutas.py` junta todos los `usuario_id`
  (`solicitante_id`, `responsable_id` y `actor_id` de eventos) y llama una sola vez a
  `obtener_resumenes_por_ids(db, ids)` de `identidad`.
- `TicketDetalle` incluye `eventos` ordenados por `id ASC`, cada uno con `id`, `accion`, `actor`
  (`UsuarioResumen`), `estado_anterior`, `estado_nuevo`, `responsable_anterior`, `responsable_nuevo`,
  `nota` y `ocurrido_en`.

### 3. Front sin router
- Se mantiene la navegación por estado en `App.tsx` (`ticketSeleccionadoId: number | null`).
- En la vista de agente se conserva el encabezado `Vista de agente` (compatibilidad con ola 1) y se
  muestra `ColaDeTickets` debajo; al elegir un ticket se abre `DetalleTicket` con botón «Volver».
- En `CrearTicket`, la confirmación del ticket creado incluye botón «Ver detalle» para que el solicitante
  abra `DetalleTicket` directamente.
