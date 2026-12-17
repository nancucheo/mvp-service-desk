# Tasks

## 1. Aceptación y permisos
- [x] 1.1 Escribir `tests/aceptacion/tomar-y-mis-tickets.feature` y `tests/aceptacion/test_tomar_y_mis_tickets.py`.
- [x] 1.2 Agregar CP-10 (sin sesión `/api/mis-tickets` → 401), CP-11 (Pedro `/api/mis-tickets` → 403),
  CP-12 (María `/api/mis-tickets` → 200), CP-13 (sin sesión `POST /api/tickets/1/tomar` → 401) y CP-14
  (María `POST /api/tickets/1/tomar` → 403) a `tests/seguridad/matriz-permisos.yaml`.

## 2. Backend
- [x] 2.1 Dominio (`permisos.py`, `errores.py`, `tomar_ticket`) + tests unitarios.
- [x] 2.2 Repositorio (`listar_por_solicitante`, `actualizar_con_evento` atómico con `version`) + servicio + rutas (`GET /api/mis-tickets`, `POST /api/tickets/{ticket_id}/tomar`) + tests + `make openapi`.

## 3. Front
- [x] 3.1 `useMisTickets` y `useTomarTicket` en `consultas.ts`.
- [x] 3.2 `MisTickets.tsx`, botón «Tomar» en `ColaDeTickets.tsx` y `DetalleTicket.tsx`, e integración en `App.tsx`.

## 4. Cierre
- [x] 4.1 `make format`, `make lint`, `make test` y `make acceptance` en verde; archivar y commitear.
