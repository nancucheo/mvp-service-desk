# Proposal

## Why

Con la ola 1 ya existen tickets y su primer evento en D1, pero nadie puede verlos: el agente tiene una
vista vacía y el solicitante no puede consultar el detalle ni el historial del ticket que creó. Esta ola
habilita la visibilidad completa del alcance mínimo: la cola de tickets para el agente y el detalle con
historial inmutable para ambos perfiles.

Mueve **O-01** (ver todos los tickets en la cola), **O-02** (ver quién tiene cada ticket) y **O-03**
(saber qué pasó con cada ticket y cuándo).

## What Changes

- **F-06 · Cola de todos los tickets** (J-04 · paso 1; J-05 · paso 6; D-18): el agente ve todos los
  tickets ordenados por estado (`Abierto`, `En progreso`, `Esperando confirmación`, `Cerrado`,
  `Cancelado`) y por antigüedad dentro de cada estado, con el responsable a la vista; sin búsqueda ni
  filtros. El solicitante no puede acceder a la cola.
- **F-04 · Detalle de un ticket con su historial** (J-01 · paso 6; J-03 · paso 2; J-05 · paso 5;
  ADR-004): tanto el agente (sobre cualquier ticket) como el solicitante (solo sobre sus propios tickets)
  pueden ver el detalle completo de un ticket y su lista cronológica de eventos inmutables.

## Capabilities

### New Capabilities

- `cola-de-tickets`: listado de todos los tickets para el perfil agente, ordenado por estado y
  antigüedad, mostrando el responsable.
- `detalle-e-historial`: vista de detalle de un ticket con su historial cronológico de eventos y control
  de acceso por perfil/propiedad.

### Modified Capabilities

Ninguna.

## Impact

- **Decisiones que toca:** ADR-002 (vistas por perfil), ADR-003 (estados), ADR-004 (historial visible al
  solicitante solo sobre sus tickets), ADR-007 (sin JOIN entre `tickets` y `usuario`), ADR-008
  (nomenclatura y nulos), ADR-009 (`X-Request-Id` y `usuario.id` en errores).
- **Origen:** `docs/mvps/MVP01-tickets-de-soporte/MVP01-tickets-de-soporte-v1.md` (Ola 2: F-06 y F-04).
