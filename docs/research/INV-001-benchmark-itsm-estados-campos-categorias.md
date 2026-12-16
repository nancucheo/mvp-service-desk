# INV-001 · Benchmark ITSM: estados, campos y categorías de tickets

| | |
|---|---|
| **Fecha** | 2026-12-14 |
| **Origen** | Trabajo previo, hecho antes del reloj en un proyecto de ensayo anterior |
| **Estado** | Completada (con un punto sin verificar, ver §6) |
| **Hecha por** | JP, con investigación asistida por Claude (Anthropic) en una sesión de chat |
| **Pregunta** | ¿Qué estados, categorías y campos obligatorios usan las herramientas ITSM de referencia, y qué mínimo común aplica a una v1 de tickets de soporte interno? |
| **Herramientas revisadas** | Jira Service Management (JSM), Zendesk, ManageEngine ServiceDesk Plus (SDP). Complementos: Freshservice, ITIL 4 |
| **Fuera de alcance** | Volumen y peaks de tickets; origen del "Business System" (SUMA, Danaher, Vista). Se pueden registrar como investigaciones aparte |

Este documento registra **hallazgos**, no decisiones. Las decisiones que se apoyen en él se registran en
`../DECISIONS.md` y citan este ID.

---

## 1. Estados

### Jira Service Management

- **Workflow por defecto** (proyecto de servicio básico): `Waiting for Triage` → `Waiting for Support` →
  `Waiting for Customer` → `Resolved`. Cada estado tiene un **nombre visible para el cliente** distinto del
  interno: `Waiting for Triage` se muestra como *Waiting for Support*; `Waiting for Customer` como
  *Requester Action Needed*.
- **Estados por defecto en espacios team-managed:** Open, Reopened, Pending, Work in progress, Waiting for
  customer, Waiting for support, Escalated, Done, Canceled.
- **Categorías de estado fijas:** todo estado, incluso uno personalizado, pertenece a *To do*,
  *In progress* o *Done*. Atlassian cerró como *Won't Fix* la petición de agregar más categorías: un
  conjunto cerrado le permite construir funciones encima (progreso, reportes).
- **Resolución separada del estado:** el campo *Resolution* trae por defecto *Done*, *Won't do* y
  *Duplicate*. "Cancelado" puede modelarse como resolución en vez de como estado.
- **Un workflow por tipo de trabajo:** Atlassian recomienda workflows inspirados en ITIL para Incidentes,
  Solicitudes de servicio (con y sin aprobación), Cambios y Problemas.
- **Esperas y SLA (comunidad, no documentación oficial):** *Waiting for customer* suele pausar el SLA;
  *Pending* sigue contando. En la comunidad se comenta que el workflow de Incidentes no tiene los estados
  de espera por cliente o soporte.

### Zendesk

- **Seis estados estándar:** New, Open, Pending, On-hold, Solved, Closed. Cada uno indica a quién le toca
  actuar.
- *New* pasa automáticamente a *Open* al asignarse un agente, y **no se puede volver a New**.
- *Pending* = se espera al solicitante. *On-hold* = se espera a un tercero; el solicitante lo ve como
  *Open*. On-hold es opcional y lo activa un administrador.
- *Solved* se puede reabrir. *Closed* lo pone el sistema: el agente no puede cerrar a mano, y si el
  solicitante responde a un ticket cerrado se crea un ticket de seguimiento.
- Los estados personalizados se agrupan bajo categorías (Open, Pending, On-hold, Solved). La categoría,
  no la etiqueta, define cómo se comportan SLA y automatizaciones.

### ManageEngine ServiceDesk Plus

- **Estados por defecto, no borrables:** Open, Onhold, Resolved, Closed.
- Los estados son de dos tipos: *In Progress* y *Completed*.
- **On Hold es el único estado "en curso" por defecto que detiene el temporizador del SLA**, para que
  esperar al solicitante o una aprobación no cuente como incumplimiento.
- El ciclo de vida permite **exigir campos al entrar a un estado**: por ejemplo, el técnico para pasar a
  *Assigned* o la resolución para pasar a *Resolved*.
- Ejemplo de ciclo documentado: Open, Approval, Assigned, In Progress, (provisión de activo), y
  Closed/Rejected/Cancelled.

### Freshservice (complemento)

- El agente pasa el ticket a *Resolved* cuando cree haberlo solucionado; **el solicitante confirma y lo
  cierra** (*Closed*). Los temporizadores de SLA están apagados en Resolved y Closed.

### Patrón común

Abierto → (en progreso) → resuelto → confirmado por el solicitante → cerrado, más cancelado. Las
diferencias están en (a) si "en progreso" es un estado explícito (JSM sí; Zendesk no, usa Open con
responsable) y (b) cuántos estados de espera existen, que sirven principalmente para pausar el SLA.

---

## 2. Categorías y tipos

### JSM: tres niveles

- **Request type:** lo que elige el solicitante en el portal (p. ej. *Get IT help*, *Request a new
  account*). Su nombre y descripción se escriben en lenguaje del cliente.
- **Work type:** el tipo interno que da campos y workflow. Un work type puede tener varios request types;
  un request type tiene un solo work type.
- **Work category:** los grupos ITIL. Son cinco: service requests, incidents, problems, changes y
  post-incident reviews. La mayoría de los request types caen en service requests.
- **Defaults del proyecto básico:** work types *IT Help, Purchase, Change, Fault, Access*; request types
  *Get IT Help* y *Request a new account*.
- **Consecuencia:** el solicitante nunca elige "incidente" o "solicitud"; el tipo ITIL se deriva del
  request type.

### Zendesk

- Campo de sistema **Type** con cuatro valores fijos: *Question, Incident, Problem, Task*. No se puede
  modificar; si se desactiva, todo ticket queda como Incident.
- Permite vincular incidentes a un problema: al resolver el problema se resuelven los incidentes
  vinculados.

### ServiceDesk Plus

- Separa **plantillas de incidente** y **plantillas de servicio** (catálogo). Las plantillas precargan
  campos y se pueden mostrar u ocultar al solicitante.

### ITIL 4 (definiciones)

- **Incidente:** interrupción no planificada de un servicio o baja de su calidad.
- **Solicitud de servicio:** pedido de un usuario que inicia una acción de servicio ya acordada (acceso,
  licencia, equipo, información).
- **Prioridad = impacto × urgencia.** La urgencia la define el usuario; el impacto lo fija normalmente el
  técnico.

---

## 3. Campos obligatorios para crear un ticket

| Herramienta | Obligatorio por defecto | Comentario |
|---|---|---|
| ServiceDesk Plus | Plantilla, solicitante, asunto, descripción | En la plantilla de incidente todo campo se puede quitar excepto estado, asunto y descripción |
| Zendesk | Asunto (y descripción) | El resto lo genera el sistema (ID) o es opcional |
| JSM | Summary (y Description) | Incluso en Cambios recomienda dejar como obligatorios solo Summary y Description. Puede renombrar Summary para el cliente (p. ej. "What do you need?") |

**Campos de la vista del agente en JSM** (no los llena el solicitante):

- Solicitud de servicio: Urgency, Impact, Pending reason, Product categorization, Operational
  categorization.
- Incidente: además Affected services, Affected hardware, Severity, Source.
- Problema: además Root cause, Workaround, Investigation reason.

**Campos por formulario en la receta IT de Zendesk** (ejemplo oficial, no un estándar):

| Formulario | Campos propios | ¿Obligatorio para el solicitante? |
|---|---|---|
| Incidente ("Report an Outage or Issue") | ¿A quiénes afecta?, Ubicación | No |
| Problema | Causa raíz, Estado del problema | Formulario **solo para agentes** |
| Cambio | Tipo de cambio, Riesgo, Plan de implementación, Plan de rollback; aprobación CAB | **Sí** (y aprobación CAB obligatoria para el agente) |
| Hardware | Modelo de laptop, ¿incluye monitor?, Modelo de móvil | No (editables) |
| Software nuevo | Marca, paquete, versión, número de licencias | No (editables) |
| Software existente | Paquete (obligatorio), tipo de pedido, aprobación de jefatura | Solo el paquete |

---

## 4. Hallazgos

1. **El mínimo común obligatorio es asunto + descripción** (más solicitante, que pone el sistema). El
   enunciado pide título, descripción y categoría: coincide con ese mínimo.
2. **Lo que varía por categoría son guías o plantillas, no campos obligatorios.** La excepción son los
   Cambios, que exigen riesgo, plan y rollback.
3. **El tipo ITIL se deriva de la categoría que elige el solicitante**; no se le pregunta directamente.
4. **Problemas y Cambios son procesos internos:** el formulario de Problema es solo para agentes y el de
   Cambio lleva aprobación del CAB. Incidentes y Solicitudes son lo que crea un empleado.
5. **Hay un patrón común de estados** (abierto → resuelto → confirmado → cerrado, más cancelado). Los
   estados de espera existen sobre todo para pausar el SLA.
6. **Las categorías de estado fijas** (To do / In progress / Done) permiten métricas estables aunque se
   agreguen estados.
7. **Los estados se nombran distinto según quién mira** (interno vs visible para el solicitante).
8. **Se pueden exigir campos al cambiar de estado** (p. ej. nota de resolución al resolver).

---

## 5. Preguntas de diseño que esta investigación informa

Las respuestas se deciden en el MVP y se registran en [`../DECISIONS.md`](../DECISIONS.md).

- ¿"Sin asignar" es un estado o un atributo (responsable vacío)? → §1 Zendesk (New→Open al asignar) y JSM.
- ¿Hace falta un estado de espera por el solicitante si no hay SLA? → §1 SDP (On Hold) y JSM.
- ¿Cancelado es estado o resolución? → §1 JSM (Resolution).
- ¿Un workflow para todos los tipos o uno por tipo? → §1 JSM.
- ¿Qué categorías y qué tipos ITIL cubre la v1? → §2 y §4.4.
- ¿Campos por categoría o plantilla de descripción? → §3 y §4.2.
- ¿Qué ve el solicitante vs el agente? → §1 JSM (nombres visibles) y §3 (vista del agente).

---

## 6. No verificado

- **Estados y transiciones exactos de los workflows ITSM de Incidente y Solicitud de servicio en JSM.**
  Las páginas de Atlassian se cargan con JavaScript y solo se obtuvo el índice. Verificable en una
  instancia gratuita de JSM.
- Las afirmaciones marcadas como "comunidad" vienen del foro de Atlassian, no de la documentación
  oficial.

---

## 7. Fuentes (consultadas el 2026-12-14)

**Jira Service Management**
- Configuración por defecto (estados, work types, request types): https://support.atlassian.com/jira-cloud-administration/docs/default-configurations-for-jira-service-management/
- Qué es un estado y sus categorías: https://support.atlassian.com/jira-cloud-administration/docs/what-is-a-workflow-status/
- Estados, prioridades y resoluciones por defecto: https://confluence.atlassian.com/servicedeskcloud/issue-statuses-priorities-and-resolutions-1097176114.html
- Estados en espacios team-managed: https://support.atlassian.com/jira-service-management-cloud/docs/manage-how-work-flows-in-your-team-managed-service-project/
- Workflows ITIL recomendados: https://support.atlassian.com/jira-service-management-cloud/docs/which-service-project-workflows-help-teams-work-better/
- Work categories: https://support.atlassian.com/jira-service-management-cloud/docs/what-are-ticket-categories/
- Request types en ITSM: https://support.atlassian.com/jira-service-management-cloud/docs/what-are-request-types-in-itsm/
- Request type vs work type: https://support.atlassian.com/jira-service-management-cloud/docs/whats-the-difference-between-request-types-and-issue-types/
- Work types por defecto y sus campos: https://support.atlassian.com/jira-service-management-cloud/docs/what-are-default-system-issue-types/
- Campos de un incidente: https://support.atlassian.com/jira-service-management-cloud/docs/default-fields-in-an-agents-view-of-an-incident/
- Campos de una solicitud de cambio: https://support.atlassian.com/jira-service-management-cloud/docs/default-form-fields-for-change-requests/
- Configurar request types (Data Center): https://confluence.atlassian.com/servicemanagementserver0509/setting-up-request-types-1252003121.html
- Atlassian, service request vs incidente: https://www.atlassian.com/it-service/it-support-and-devops-report
- Comunidad, categorías de estado (Won't Fix): https://community.atlassian.com/forums/Jira-questions/How-can-I-create-a-status-category/qaq-p/764219
- Comunidad, Waiting for support vs Pending: https://community.atlassian.com/t5/Jira-Service-Management/Where-can-I-find-the-explanation-definition-of-the-different/qaq-p/1482389
- Comunidad, workflow de incidentes sin estados de espera: https://community.atlassian.com/forums/Jira-Service-Management/JSM-manual-for-ITSM-template-Which-fields-statuses-to-use-for/qaq-p/1627765

**Zendesk**
- Ciclo de vida y estados: https://support.zendesk.com/hc/en-us/articles/8263915942938-About-the-ticket-lifecycle-and-ticket-statuses
- Estados según el handbook de GitLab: https://handbook.gitlab.com/handbook/security/customer-support-operations/docs/zendesk/tickets
- Valores del campo Type: https://support.zendesk.com/hc/en-us/articles/4408881729434-How-can-I-add-additional-ticket-type-options
- Campos de ticket (referencia de API vía Workato): https://docs.workato.com/connectors/zendesk/ticket-fields
- Receta de campos y formularios IT: https://support.zendesk.com/hc/en-us/articles/4408882397082

**ManageEngine ServiceDesk Plus**
- Plantillas de incidente: https://www.manageengine.com/products/service-desk-msp/help/adminguide/configurations/helpdesk/request_template.html
- Campos obligatorios por defecto: https://pitstop.manageengine.com/portal/en/kb/articles/how-to-resolve-servicedesk-plus-cloud-applications-mananger-integration-fail-due-to-mandatory-fields-in-default-incident-template
- Estados y temporizador: https://help.servicedeskplus.com/configurations/helpdesk/configuring-status.html
- Ciclo de vida y campos por transición: https://www.manageengine.com/products/service-desk-msp/help/adminguide/configurations/helpdesk/what-is-request-life-cycle.html
- Ejemplo de ciclo de vida: https://help.servicedeskplus.com/what-is-request-life-cycle

**Otros**
- Freshservice, Resolved vs Closed: https://support.freshservice.com/en/support/solutions/articles/156452-customizing-service-desk-statuses
- Matriz de prioridad ITIL (impacto × urgencia): https://blog.invgate.com/itil-priority-matrix
- GLPI, urgencia del usuario vs impacto del técnico: https://github.com/glpi-project/doc/blob/develop/source/modules/assistance/prioritymatrix.rst
- ITIL 4, incidente vs solicitud: https://www.motadata.com/blog/incident-vs-service-request
