# Proposal

## Why

Hoy las ~800 personas de CoFake piden soporte por correo y planillas, y nadie sabe cuántas solicitudes
hay abiertas, cuánto demoran ni quién las tiene. La propuesta del canvas de **MVP01 v1** es un Service
Desk donde cada solicitud es un ticket con estado, responsable e historial. Esta ola pone el primer
eslabón: entrar con un perfil y convertir cada solicitud en un ticket. Sin tickets no hay cola, ni
responsable, ni dashboard.

Mueve **O-01** (saber cuántos tickets hay realmente): cada solicitud que entra por el Service Desk queda
contada desde que se crea. Prepara **O-03** (saber qué pasó con cada ticket): la creación es el primer
evento del historial.

## What Changes

- **F-01 · Entrar como un usuario de ejemplo de CoFake** (J-01 · paso 2; J-05 · paso 1): cualquier
  persona elige un usuario de ejemplo, solicitante o agente, sin contraseña. El perfil del usuario
  elegido decide qué ve y qué puede hacer. Puede salir y entrar como otro usuario.
- **F-02 · Crear un ticket** (J-01 · pasos 3 y 4; J-02 · paso 2; J-03 · paso 1): María, Jorge y Camila
  (solicitantes) eligen una categoría en su lenguaje, la descripción se precarga con la plantilla de esa
  categoría, completan título y descripción y crean el ticket. El ticket queda Abierto, sin
  responsable, con el tipo ITIL derivado de la categoría y su creación registrada.
- Pedro, Ana y Patricia (agentes) entran a la vista de agente, que en esta ola todavía no tiene cola ni
  dashboard (olas 2 y 4), y no pueden crear tickets.

## Capabilities

### New Capabilities

- `acceso-simulado`: entrar como un usuario de ejemplo con perfil solicitante o agente, y que el perfil
  defina la vista y los permisos.
- `creacion-de-tickets`: el catálogo de categorías con su tipo ITIL y plantilla, y la creación de un
  ticket por un solicitante.

### Modified Capabilities

Ninguna: no hay specs vigentes en `openspec/specs/`.

## Impact

- **Métricas del canvas que ayuda a medir:** el numerador de la adopción (tickets creados en el Service
  Desk, MVP01 v1 · D-10) y la base de la señal de O-01 (cuántos tickets hay).
- **Decisiones que toca:** ADR-002 (autenticación simulada y dos perfiles), ADR-003 (Crear: solo el
  solicitante; el ticket nace Abierto), ADR-004 (la creación deja su evento), ADR-001 (sin prioridad ni
  categorización automática). Del starter: ADR-ST-010, ADR-ST-011, ADR-ST-012, ADR-ST-013, ADR-ST-014,
  ADR-ST-016. Registra ADR-006 (sesión simulada), ADR-007 (modelo de datos), ADR-008 (nomenclatura,
  nulos y vacíos) y ADR-009 (correlación `X-Request-Id`/`usuario.id` y caché de catálogos), que valen
  para las seis olas.
- **Origen:** `docs/mvps/MVP01-tickets-de-soporte/MVP01-tickets-de-soporte-v1.md` (MVP01 v1, Cerrado) y
  `docs/mvps/MVP01-tickets-de-soporte/prototipo-v1/README.md` (pantallas `index.html` y
  `j01-conseguir-un-acceso.html` · Crear ticket).
