# Design

## Decisions

### 1. Dominio: transición `tomar_ticket` y permisos en un solo lugar (ADR-003)
- `tickets/dominio/permisos.py`: `puede_tomar(perfil: str) -> bool` (solo agente) y
  `puede_ver_mis_tickets(perfil: str) -> bool` (solo solicitante).
- `tickets/dominio/errores.py`: `ConflictoDeEstadoError(Exception)`.
- `tickets/dominio/__init__.py`: `tomar_ticket(ticket, actor)` valida `puede_tomar` y que
  `ticket.estado == Estado.ABIERTO`; devuelve `(ticket_actualizado, evento_tomar)` con `estado =
  Estado.EN_PROGRESO`, `responsable_id = actor.usuario_id`, `actualizado_en = actor.ahora`, `version =
  ticket.version + 1`.

### 2. Concurrencia optimista y atomicidad en D1 (ADR-004, ADR-007)
- `RepositorioD1DeTickets.actualizar_con_evento(ticket, evento)` ejecuta un solo `batch()`:
  1. `UPDATE ticket SET estado = ?, responsable_id = ?, actualizado_en = ?, version = ? WHERE id = ? AND version = ? RETURNING id`
  2. `INSERT INTO evento_ticket (...) SELECT ... FROM ticket WHERE id = ? AND version = ?` (con la nueva versión).
- Si el `UPDATE` no devuelve filas (otro agente tomó el ticket primero), el `INSERT ... SELECT` tampoco
  inserta nada y el repositorio lanza `ConflictoDeEstadoError` → `409 Conflict`.

### 3. Contrato de la API (ola 3)
| Método y ruta | Sesión | Respuesta |
|---|---|---|
| `GET /api/mis-tickets` | Solicitante | 200 `[Ticket]` del solicitante (`creado_en DESC, id DESC`); 401; 403 agente |
| `POST /api/tickets/{ticket_id}/tomar` | Agente | 200 `Ticket`; 401; 403 solicitante; 404 inexistente; 409 no está Abierto o conflicto de versión |

### 4. Front
- `MisTickets.tsx` en `web/src/features/tickets/`: lista los tickets del solicitante debajo de
  `CrearTicket` en `App.tsx`, con estado, responsable y botón «Ver detalle».
- Botón «Tomar» en `ColaDeTickets.tsx` y en `DetalleTicket.tsx` cuando el usuario es agente y el ticket
  está `abierto`, usando `useTomarTicket()` e invalidando `cola`, `detalle` y `mis-tickets`.
