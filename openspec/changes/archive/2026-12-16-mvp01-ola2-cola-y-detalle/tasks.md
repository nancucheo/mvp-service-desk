# Tasks

## 1. Aceptación y permisos (ADR-ST-011)
- [x] 1.1 Escribir `tests/aceptacion/cola-y-detalle.feature` y `tests/aceptacion/test_cola_y_detalle.py`
  con etiquetas `@F_04`, `@F_06`, `@change_mvp01_ola2_cola_y_detalle`.
- [x] 1.2 Agregar a `tests/seguridad/matriz-permisos.yaml` los casos CP-06 (sin sesión lee cola → 401),
  CP-07 (María lee cola → 403), CP-08 (Pedro lee cola → 200) y CP-09 (sin sesión lee detalle → 401).

## 2. Backend (skill dev-backend-python)
- [x] 2.1 Dominio (`tickets/dominio/`): `puede_ver_cola`, `puede_ver_ticket`, `TicketNoEncontradoError` y
  métodos `listar_tickets` y `obtener_detalle` en `RepositorioDeTickets`; tests unitarios.
- [x] 2.2 Repositorio D1 (`tickets/repositorio.py`): `listar_tickets` (ordenado por prioridad de estado y
  `creado_en ASC, id ASC`) y `obtener_detalle` (ticket + `categoria_nombre` + eventos en `id ASC`); tests
  en SQLite.
- [x] 2.3 Servicio y rutas (`tickets/servicio.py`, `tickets/rutas.py`): `GET /api/tickets` y
  `GET /api/tickets/{ticket_id}` resolviendo usuarios con una sola llamada `obtener_resumenes_por_ids`;
  tests con `TestClient` y regenerar `docs/openapi.json` con `make openapi`.

## 3. Front (skill dev-frontend-react)
- [x] 3.1 Consultas `useColaDeTickets` y `useDetalleTicket` en `web/src/features/tickets/consultas.ts`.
- [x] 3.2 Componentes `ColaDeTickets` y `DetalleTicket`, botón «Ver detalle» en `CrearTicket`, y
  integración en `App.tsx` (manteniendo `Vista de agente`).

## 4. Cierre
- [x] 4.1 `make format`, `make lint`, `make test` y `make acceptance` en verde.
