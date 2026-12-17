# detalle-e-historial Specification

## Purpose

Permite consultar el detalle completo de un ticket junto con su historial cronológico de eventos
inmutables, restringiendo el acceso del solicitante únicamente a sus propios tickets.

## Requirements

### Requirement: Ver detalle e historial de un ticket
El sistema SHALL mostrar el detalle de un ticket (número, título, descripción, categoría, tipo ITIL,
estado, solicitante, responsable y fechas) junto con su historial de eventos en orden cronológico.
(Fuente: F-04 · J-01 · paso 6; ADR-004)

#### Scenario: María ve el detalle e historial de su propio ticket
- **GIVEN** que María (solicitante) creó un ticket
- **WHEN** abre el detalle de ese ticket
- **THEN** ve la descripción, el estado Abierto y el evento Crear realizado por María

#### Scenario: Pedro (agente) ve el detalle e historial del ticket de María
- **GIVEN** que María creó un ticket
- **WHEN** Pedro (agente) abre ese ticket desde la cola
- **THEN** ve el detalle completo y el evento Crear en el historial

### Requirement: El solicitante solo ve sus propios tickets
El sistema MUST ocultar al solicitante los tickets creados por otra persona, respondiendo 404 para no
revelar su existencia. (Fuente: F-04; ADR-002, ADR-004)

#### Scenario: Jorge intenta ver un ticket de María
- **GIVEN** que María creó un ticket
- **WHEN** Jorge (solicitante) solicita el detalle de ese ticket por API
- **THEN** el sistema responde 404

#### Scenario: Sin sesión intenta ver el detalle de un ticket
- **GIVEN** que existe un ticket
- **WHEN** una persona sin sesión solicita su detalle por API
- **THEN** el sistema responde 401
