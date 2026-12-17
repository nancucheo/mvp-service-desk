# mis-tickets Specification

## Purpose

Permite al solicitante consultar la lista de sus propios tickets con estado y responsable, sin ver los de
otras personas.

## Requirements

### Requirement: El solicitante ve solo sus propios tickets
El sistema SHALL mostrar al solicitante únicamente los tickets creados por él, con su estado actual y
responsable (o «Sin asignar»), y acceso a su detalle. (Fuente: F-03 · J-01 · paso 5; J-02 · paso 3;
ADR-002)

#### Scenario: María ve sus tickets y no los de Jorge
- **GIVEN** que María creó «Acceso al ERP» y Jorge creó «Notebook no enciende»
- **WHEN** María mira «Mis tickets»
- **THEN** ve «Acceso al ERP» y no ve «Notebook no enciende»

### Requirement: Solo un solicitante accede a Mis tickets
El sistema MUST rechazar con 403 a un agente y con 401 sin sesión al consultar «Mis tickets».
(Fuente: F-03; ADR-002)

#### Scenario: Pedro consulta Mis tickets por API
- **GIVEN** que Pedro (agente) inició sesión
- **WHEN** consulta `/api/mis-tickets`
- **THEN** el sistema responde 403
