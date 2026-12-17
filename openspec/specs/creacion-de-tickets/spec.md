# creacion-de-tickets Specification

## Purpose

Permite que un solicitante convierta su solicitud de soporte en un ticket, eligiendo una categoría en su
propio lenguaje que precarga una plantilla y de la que se deriva el tipo ITIL.

## Requirements

### Requirement: Catálogo de categorías
El sistema SHALL ofrecer al solicitante un catálogo de siete categorías en su lenguaje, cada una con su
tipo ITIL (Incidente o Solicitud de servicio) y su plantilla de descripción. El solicitante elige la
categoría, nunca el tipo ITIL. (Fuente: F-02 · J-01 · paso 3; S-04)

#### Scenario: El solicitante ve las siete categorías
- **GIVEN** que la persona entró como María (solicitante)
- **WHEN** empieza a crear un ticket
- **THEN** puede elegir entre siete categorías, con estos tipos ITIL y plantillas:

| Categoría | Tipo ITIL | Plantilla |
|---|---|---|
| Falla de equipo | Incidente | Equipo, qué falla, desde cuándo, a quiénes afecta |
| Falla de sistema o aplicación | Incidente | Sistema, pasos para reproducir, mensaje de error, a quiénes afecta |
| Red, correo o conectividad | Incidente | Ubicación, qué no funciona, desde cuándo |
| Acceso o cuenta | Solicitud de servicio | Sistema, usuario, permiso requerido, jefatura que aprueba |
| Equipo nuevo o periférico | Solicitud de servicio | Tipo, modelo, justificación |
| Software o licencia | Solicitud de servicio | Software, versión, cantidad de licencias |
| Consulta | Solicitud de servicio | Pregunta |

- **AND** no se le pide elegir el tipo ITIL, la prioridad ni otros campos

### Requirement: La categoría precarga la plantilla
Al elegir una categoría, el sistema SHALL precargar la descripción con la plantilla de esa categoría, y
el solicitante MUST poder completarla o editarla antes de crear el ticket. La plantilla es una guía, no
un conjunto de campos obligatorios. (Fuente: F-02 · J-01 · paso 3; S-04)

#### Scenario: María elige «Acceso o cuenta»
- **GIVEN** que María está creando un ticket con la descripción vacía
- **WHEN** elige la categoría «Acceso o cuenta»
- **THEN** la descripción se precarga con «Sistema, usuario, permiso requerido, jefatura que aprueba»
- **AND** María puede reemplazar ese texto por el suyo

### Requirement: Crear un ticket
El solicitante MUST poder crear un ticket con título, descripción y categoría. El ticket nuevo SHALL
quedar en estado Abierto, sin responsable, con el tipo ITIL derivado de su categoría, con el solicitante
que lo creó y con la hora de creación. El solicitante ve que su ticket quedó creado y en qué estado.
(Fuente: F-02 · J-01 · paso 4; J-02 · paso 2; J-03 · paso 1; ADR-003)

#### Scenario: María pide un acceso
- **GIVEN** que María (solicitante) entró al Service Desk y la hora es 2026-12-01T12:00:00Z
- **WHEN** crea un ticket con título «Acceso al sistema de remuneraciones», su descripción y la categoría
  «Acceso o cuenta»
- **THEN** ve que su ticket quedó creado en estado Abierto
- **AND** el ticket tiene tipo Solicitud de servicio, no tiene responsable y su solicitante es María
- **AND** su hora de creación es 2026-12-01T12:00:00Z

#### Scenario: Jorge reporta una falla de equipo
- **GIVEN** que Jorge (solicitante) entró al Service Desk
- **WHEN** crea un ticket en la categoría «Falla de equipo» con la plantilla completada
- **THEN** el ticket queda Abierto con tipo Incidente
- **AND** su solicitante es Jorge

#### Scenario: Camila deja una consulta
- **GIVEN** que Camila (solicitante) entró al Service Desk
- **WHEN** crea un ticket en la categoría «Consulta» con su pregunta
- **THEN** el ticket queda Abierto con tipo Solicitud de servicio

### Requirement: Título, descripción y categoría son obligatorios
El sistema MUST rechazar un ticket sin título, sin descripción o sin una categoría del catálogo, o con
un título de más de 120 caracteres o una descripción de más de 4.000, decir qué dato falta o no es
válido, y no crear nada. Un texto con solo espacios cuenta como vacío. (Fuente: F-02 · J-01 · paso 4;
enunciado · Alcance mínimo 1; JP · largos máximos)

#### Scenario: Ticket sin título
- **GIVEN** que María (solicitante) entró al Service Desk
- **WHEN** intenta crear un ticket con el título en blanco, una descripción y la categoría «Consulta»
- **THEN** el sistema le dice que falta el título
- **AND** no se crea ningún ticket

#### Scenario: Título con solo espacios
- **GIVEN** que María (solicitante) entró al Service Desk
- **WHEN** intenta crear un ticket con el título «   », una descripción y la categoría «Consulta»
- **THEN** el sistema le dice que falta el título
- **AND** no se crea ningún ticket

#### Scenario: Título demasiado largo
- **GIVEN** que María (solicitante) entró al Service Desk
- **WHEN** intenta crear un ticket con un título de 121 caracteres, una descripción y la categoría
  «Consulta»
- **THEN** el sistema le dice que el título admite hasta 120 caracteres
- **AND** no se crea ningún ticket

#### Scenario: Categoría que no está en el catálogo
- **GIVEN** que María (solicitante) entró al Service Desk
- **WHEN** intenta crear un ticket con la categoría «Impresoras»
- **THEN** el sistema le dice que la categoría no es válida
- **AND** no se crea ningún ticket

### Requirement: Solo un solicitante crea tickets
El sistema MUST rechazar que un agente cree un ticket. (Fuente: F-02; ADR-003 · acción Crear)

#### Scenario: Pedro intenta crear un ticket
- **GIVEN** que la persona entró como Pedro (agente)
- **WHEN** intenta crear un ticket con título, descripción y categoría válidos
- **THEN** el sistema lo rechaza porque su perfil no puede crear tickets
- **AND** no se crea ningún ticket

### Requirement: La creación queda registrada
El sistema SHALL registrar la creación de cada ticket como el primer evento de su historial, en la misma
operación que crea el ticket: quién lo creó, cuándo, la acción Crear, el estado nuevo Abierto y sin
responsable. Si el evento no se puede guardar, el ticket tampoco se crea. (Fuente: F-02 · J-01 · paso
4; ADR-004)

#### Scenario: El historial nace con la creación
- **GIVEN** que María (solicitante) entró al Service Desk y la hora es 2026-12-01T12:00:00Z
- **WHEN** crea un ticket en la categoría «Acceso o cuenta»
- **THEN** el historial del ticket tiene un solo evento
- **AND** ese evento dice que María lo creó a las 2026-12-01T12:00:00Z y que quedó Abierto, sin
  responsable
