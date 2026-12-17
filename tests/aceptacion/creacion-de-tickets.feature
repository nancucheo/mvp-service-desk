@creacion_de_tickets @F_02 @O_01 @change_mvp01_ola1_entrar_y_crear_ticket
Feature: Creación de tickets
  Permite que un solicitante convierta su solicitud de soporte en un ticket,
  eligiendo una categoría en su propio lenguaje que precarga una plantilla
  y de la que se deriva el tipo ITIL.

  @CP_04
  Scenario: El solicitante ve las siete categorías
    Given que el solicitante "María" entró al Service Desk
    When revisa las categorías disponibles
    Then puede elegir las 7 categorías del catálogo
    And no se le pide tipo ITIL ni prioridad

  Scenario: María elige Acceso o cuenta y se precarga la plantilla
    Given que el solicitante "María" entró al Service Desk
    When elige la categoría "Acceso o cuenta"
    Then la descripción se precarga con "Sistema, usuario, permiso requerido, jefatura que aprueba"
    And puede reemplazar la descripción por "Sistema de remuneraciones, usuaria María, lectura, aprueba Gerencia"

  @CP_03
  Scenario: María pide un acceso
    Given que el solicitante "María" entró al Service Desk
    When crea un ticket en "Acceso o cuenta" con título "Acceso al sistema de remuneraciones" y descripción "Sistema de remuneraciones, usuaria María, lectura, aprueba Gerencia"
    Then ve la confirmación del ticket en estado "Abierto" con tipo "Solicitud de servicio"
    And la hora de creación del ticket es "2026-12-01T12:00:00"

  Scenario: Jorge reporta una falla de equipo
    Given que el solicitante "Jorge" entró al Service Desk
    When crea un ticket en "Falla de equipo" con título "Notebook no enciende" y descripción "ThinkPad T14, no da señal, desde hoy 09:00, solo a mí"
    Then ve la confirmación del ticket en estado "Abierto" con tipo "Incidente"

  Scenario: Camila deja una consulta
    Given que el solicitante "Camila" entró al Service Desk
    When crea un ticket en "Consulta" con título "¿Cómo pido una VPN?" y descripción "Necesito conectarme desde casa"
    Then ve la confirmación del ticket en estado "Abierto" con tipo "Solicitud de servicio"

  Scenario: Ticket sin título
    Given que el solicitante "María" entró al Service Desk
    When intenta enviar un ticket por API con título "", descripción "Una consulta" y categoría "consulta"
    Then la API lo rechaza con 422 indicando el campo "titulo"

  Scenario: Título con solo espacios
    Given que el solicitante "María" entró al Service Desk
    When intenta enviar un ticket por API con título "   ", descripción "Una consulta" y categoría "consulta"
    Then la API lo rechaza con 422 indicando el campo "titulo"

  Scenario: Título demasiado largo
    Given que el solicitante "María" entró al Service Desk
    When intenta enviar un ticket por API con un título de 121 caracteres
    Then la API lo rechaza con 422 indicando el campo "titulo"

  Scenario: Categoría que no está en el catálogo
    Given que el solicitante "María" entró al Service Desk
    When intenta enviar un ticket por API con título "Problema", descripción "No imprime" y categoría "impresoras"
    Then la API lo rechaza con 422 indicando el campo "categoria_id"

  @CP_02
  Scenario: Pedro intenta crear un ticket
    Given que el agente "Pedro" entró al Service Desk por API
    When intenta enviar un ticket por API con título "Prueba", descripción "Detalle" y categoría "consulta"
    Then la API lo rechaza con 403

  Scenario: El historial nace con la creación
    Given que el solicitante "María" entró al Service Desk
    When crea un ticket por API en "acceso_o_cuenta" con título "Acceso a ERP" y descripción "Necesito perfil consulta"
    Then el ticket creado queda en estado "abierto", sin responsable, con solicitante "María" y hora "2026-12-01T12:00:00"
