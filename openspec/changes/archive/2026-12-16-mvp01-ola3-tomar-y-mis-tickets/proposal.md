# Proposal

## Why

Con las olas 1 y 2 se pueden crear tickets, ver la cola y consultar el detalle con historial, pero el
agente aún no puede hacerse cargo de un ticket ni el solicitante tiene una lista con sus propias
solicitudes. Esta ola completa la asignación inicial (`Tomar`) y la visibilidad del solicitante («Mis
tickets»).

Mueve **O-02** (saber quién tiene cada ticket) y **O-03** (registrar el cambio de estado y responsable en
el historial).

## What Changes

- **F-07 · Tomar un ticket** (J-04 · paso 2; ADR-003, ADR-004): cualquier agente puede tomar un ticket en
  estado `Abierto`, pasándolo a `En progreso` y quedando como responsable, con control de concurrencia
  optimista (`version`) y su evento `Tomar` guardado atómicamente en `evento_ticket`.
- **F-03 · Ver «Mis tickets»** (J-01 · paso 5; J-02 · paso 3; ADR-002): el solicitante ve la lista de sus
  propios tickets con estado y responsable, y puede abrir el detalle de cualquiera de ellos.

## Capabilities

### New Capabilities

- `tomar-ticket`: transición `Abierto → En progreso` ejecutada por un agente, quedando como responsable y
  dejando evento `Tomar`.
- `mis-tickets`: listado de tickets propios del solicitante con estado, responsable y acceso al detalle.

### Modified Capabilities

Ninguna.

## Impact

- **Decisiones que toca:** ADR-002, ADR-003 (transición `Tomar`), ADR-004 (escritura atómica ticket +
  evento), ADR-007 (`version` para concurrencia optimista), ADR-008, ADR-009.
- **Origen:** `docs/mvps/MVP01-tickets-de-soporte/MVP01-tickets-de-soporte-v1.md` (Ola 3: F-07 y F-03).
