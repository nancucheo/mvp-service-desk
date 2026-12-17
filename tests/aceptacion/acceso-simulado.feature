@acceso_simulado @F_01 @O_01 @change_mvp01_ola1_entrar_y_crear_ticket
Feature: Acceso simulado
  Permite entrar al Service Desk como un usuario de ejemplo de CoFake, sin contraseña,
  con perfil solicitante o agente.

  @CP_05
  Scenario: La lista muestra a los usuarios de ejemplo con su perfil
    Given que la persona todavía no entró al Service Desk
    When abre el Service Desk
    Then ve a "María", "Jorge" y "Camila" con perfil solicitante
    And ve a "Pedro", "Ana" y "Patricia" con perfil agente
    And no se le pide contraseña

  Scenario: Entrar como María
    Given que la persona está en la lista de usuarios de ejemplo
    When elige entrar como "María"
    Then el Service Desk la reconoce como "María" con perfil solicitante

  Scenario: El solicitante ve la opción de crear un ticket
    Given que la persona entró como "María"
    When mira el Service Desk
    Then ve la opción de crear un ticket
    And ve que entró como "María"

  Scenario: El agente ve la vista de agente
    Given que la persona entró como "Patricia"
    When mira el Service Desk
    Then ve la vista de agente
    And no ve la opción de crear un ticket

  @CP_01
  Scenario: Crear un ticket sin haber entrado
    Given que la persona no eligió ningún usuario de ejemplo
    When intenta crear un ticket por la API
    Then la API responde 401 porque no hay un usuario elegido

  Scenario: De María a Pedro
    Given que la persona entró como "María"
    When sale y entra como "Pedro"
    Then ve la vista de agente
    And no ve la opción de crear un ticket
