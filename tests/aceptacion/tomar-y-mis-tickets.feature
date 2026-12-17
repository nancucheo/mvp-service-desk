@tomar_y_mis_tickets @F_03 @F_07 @change_mvp01_ola3_tomar_y_mis_tickets
Feature: Tomar un ticket y Mis tickets
  Permite al agente tomar un ticket Abierto (pasándolo a En progreso y quedando como responsable)
  y al solicitante ver su lista de «Mis tickets» con estado y responsable.

  Scenario: Pedro toma un ticket Abierto y María lo ve En progreso en Mis tickets
    Given que María creó el ticket "Falla de impresora" y Jorge creó "Teclado roto"
    When Pedro entra al Service Desk y toma "Falla de impresora"
    Then "Falla de impresora" queda en estado "En progreso" con responsable "Pedro"
    When Pedro abre el detalle de "Falla de impresora"
    Then el historial muestra el evento "Tomar" de "Pedro"
    When María entra al Service Desk
    Then ve "Falla de impresora" en Mis tickets con estado "En progreso" y responsable "Pedro"
    And no ve "Teclado roto" en Mis tickets

  Scenario: Ana no puede tomar un ticket que ya está En progreso
    Given que María creó el ticket "Ticket ya tomado" y Pedro lo tomó por API
    When Ana intenta tomar ese ticket por API
    Then la API responde 409
