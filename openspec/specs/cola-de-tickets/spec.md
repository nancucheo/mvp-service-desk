# cola-de-tickets Specification

## Purpose

Permite al perfil agente consultar la cola completa de tickets ordenada por estado y antigüedad, con el
responsable visible, y bloquea el acceso al perfil solicitante.

## Requirements

### Requirement: El agente ve la cola de todos los tickets
El sistema SHALL mostrar al agente todos los tickets ordenados por estado (`Abierto`, `En progreso`,
`Esperando confirmación`, `Cerrado`, `Cancelado`) y por antigüedad ascendente dentro de cada estado,
indicando número, título, estado, tipo ITIL, solicitante y responsable (o «Sin asignar»).
(Fuente: F-06 · J-04 · paso 1; D-18)

#### Scenario: Pedro ve los tickets creados en la cola
- **GIVEN** que existen tickets creados por María y Jorge
- **WHEN** Pedro (agente) abre el Service Desk
- **THEN** ve los tickets en la cola con su estado, solicitante y responsable «Sin asignar»

### Requirement: Solo el agente accede a la cola
El sistema MUST rechazar que un solicitante o una persona sin sesión consulte la cola de todos los
tickets. (Fuente: F-06; ADR-002)

#### Scenario: María intenta consultar la cola por API
- **GIVEN** que María (solicitante) inició sesión
- **WHEN** consulta la cola de tickets
- **THEN** el sistema la rechaza con 403

#### Scenario: Sin sesión intenta consultar la cola por API
- **GIVEN** que no hay sesión iniciada
- **WHEN** consulta la cola de tickets
- **THEN** el sistema la rechaza con 401
