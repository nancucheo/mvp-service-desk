# tomar-ticket Specification

## Purpose

Permite a cualquier agente tomar un ticket en estado Abierto, pasándolo a En progreso y quedando como su
responsable, con evento inmutable y rechazo si el ticket no está Abierto o si lo intenta un solicitante.

## Requirements

### Requirement: El agente toma un ticket Abierto
El sistema SHALL permitir que cualquier agente tome un ticket en estado Abierto, cambiando su estado a En
progreso, asignando al agente como responsable y registrando el evento Tomar en la misma operación.
(Fuente: F-07 · J-04 · paso 2; ADR-003, ADR-004)

#### Scenario: Pedro toma un ticket Abierto
- **GIVEN** que María creó un ticket que está en estado Abierto
- **WHEN** Pedro (agente) toma ese ticket
- **THEN** el ticket queda en estado En progreso con responsable Pedro
- **AND** el historial incluye el evento Tomar realizado por Pedro

### Requirement: Solo se toma un ticket Abierto y solo por un agente
El sistema MUST rechazar con 409 tomar un ticket que ya no está Abierto, con 403 si lo intenta un
solicitante y con 401 sin sesión. (Fuente: F-07; ADR-003)

#### Scenario: Ana intenta tomar un ticket que ya está En progreso
- **GIVEN** que Pedro ya tomó un ticket
- **WHEN** Ana intenta tomar el mismo ticket por API
- **THEN** el sistema responde 409

#### Scenario: María intenta tomar un ticket por API
- **GIVEN** que existe un ticket Abierto
- **WHEN** María (solicitante) intenta tomarlo por API
- **THEN** el sistema responde 403
