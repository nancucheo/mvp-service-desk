@cola_y_detalle @F_04 @F_06 @change_mvp01_ola2_cola_y_detalle
Feature: Cola de tickets y detalle con historial
  Permite al agente ver la cola de todos los tickets ordenada por estado y antigüedad,
  y a ambos perfiles consultar el detalle con historial (el solicitante solo sus tickets).

  @CP_08
  Scenario: Pedro ve los tickets creados en la cola y abre el detalle
    Given que María creó el ticket "Acceso al ERP" en "acceso_o_cuenta"
    When Pedro entra al Service Desk
    Then ve "Acceso al ERP" en la cola de tickets con responsable "Sin asignar"
    When Pedro abre el detalle del ticket "Acceso al ERP"
    Then ve la descripción "Permiso de consulta en ERP" y el evento "Crear" de "María"

  Scenario: María ve el detalle e historial de su propio ticket
    Given que María entró al Service Desk y creó "Consulta de VPN" en "Consulta"
    When María abre el detalle desde la confirmación
    Then ve la descripción "Pregunta de prueba" y el evento "Crear" de "María"

  Scenario: Jorge no puede ver el ticket de María por API
    Given que María creó el ticket "Ticket privado de María" en "consulta"
    When Jorge intenta consultar ese ticket por API
    Then la API responde 404

  @CP_07
  Scenario: María no puede consultar la cola por API
    Given que María inició sesión por API
    When consulta la cola de tickets por API
    Then la API responde 403
