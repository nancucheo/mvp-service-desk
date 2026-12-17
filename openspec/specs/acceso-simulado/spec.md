# acceso-simulado Specification

## Purpose

Permite entrar al Service Desk como un usuario de ejemplo de CoFake, sin contraseña, con uno de dos
perfiles (solicitante o agente) que define lo que la persona ve y lo que puede hacer.

## Requirements

### Requirement: Entrar como un usuario de ejemplo
El sistema SHALL ofrecer la lista de usuarios de ejemplo de CoFake, cada uno con su nombre y su perfil,
y la persona MUST poder entrar como cualquiera de ellos sin contraseña. Los únicos perfiles son
solicitante y agente. (Fuente: F-01 · J-01 · paso 2; J-05 · paso 1; ADR-002)

#### Scenario: La lista muestra a los usuarios de ejemplo con su perfil
- **GIVEN** que la persona todavía no entró al Service Desk
- **WHEN** abre el Service Desk
- **THEN** ve a María, Jorge y Camila con perfil solicitante
- **AND** ve a Pedro, Ana y Patricia con perfil agente
- **AND** no se le pide contraseña

#### Scenario: Entrar como María
- **GIVEN** que la persona está en la lista de usuarios de ejemplo
- **WHEN** elige a María
- **THEN** el Service Desk la reconoce como María, con perfil solicitante, hasta que salga

### Requirement: El perfil define la vista
El sistema SHALL mostrar a cada persona la vista de su perfil: el solicitante ve la opción de crear un
ticket; el agente ve la vista de agente, sin la opción de crear tickets. (Fuente: F-01 · J-01 · paso 2;
J-05 · paso 1; ADR-002, ADR-003)

#### Scenario: El solicitante ve la opción de crear un ticket
- **GIVEN** que la persona entró como María (solicitante)
- **WHEN** mira el Service Desk
- **THEN** ve la opción de crear un ticket
- **AND** ve que entró como María

#### Scenario: El agente ve la vista de agente
- **GIVEN** que la persona entró como Patricia (agente)
- **WHEN** mira el Service Desk
- **THEN** ve la vista de agente
- **AND** no ve la opción de crear un ticket

### Requirement: Sin usuario elegido no hay acceso
El sistema MUST rechazar toda consulta o acción sobre tickets de una persona que no eligió un usuario de
ejemplo, y mostrarle solo la lista para entrar. (Fuente: F-01 · J-01 · paso 2; ADR-002)

#### Scenario: Crear un ticket sin haber entrado
- **GIVEN** que la persona no eligió ningún usuario de ejemplo
- **WHEN** intenta crear un ticket
- **THEN** el sistema lo rechaza porque no hay un usuario elegido
- **AND** no se crea ningún ticket

### Requirement: Cambiar de usuario
La persona MUST poder salir y entrar como otro usuario de ejemplo; desde ese momento ve la vista y tiene
los permisos del nuevo usuario. (Fuente: F-01 · J-01 · paso 2; prototipo-v1 · selector «Entrar como» en
la barra superior)

#### Scenario: De María a Pedro
- **GIVEN** que la persona entró como María (solicitante)
- **WHEN** sale y entra como Pedro
- **THEN** ve la vista de agente
- **AND** ya no ve la opción de crear un ticket
