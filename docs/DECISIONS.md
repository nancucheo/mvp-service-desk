# DECISIONS

Índice de las decisiones del proyecto. Cada decisión vive en su propio archivo, en formato MADR
(ADR-ST-001). Aquí quedan el índice, los supuestos, los pendientes y las investigaciones.

**Cómo leer las decisiones (personas y agentes):**

- **Aceptada:** obligatoria. Sus «Reglas para agentes» se cumplen siempre. Si una tarea choca con una
  decisión aceptada, se detiene el trabajo y se discute si cambia la tarea o se propone una decisión que la
  reemplace.
- **Propuesta:** contexto, no obligatoria.
- **Reemplazada por …:** historia; no gobierna el trabajo actual.
- **Descartada:** se evaluó y no se adoptó.

Hay dos tipos de decisiones:

| Prefijo | Qué decide | Dónde |
|---|---|---|
| `ADR-NNN` | El producto | [`decisions/`](decisions/) |
| `ADR-ST-NNN` | El starter del que parte el proyecto (`mvp-starter-python`): proceso, herramientas, stack y arnés | [`decisions/starter/`](decisions/starter/) |

## Decisiones del producto

### Cómo se tomaron estas decisiones

Las decisiones del producto se toman con JP al definir el MVP (`docs/mvps/`, skill `mvp-lean-inception`).
Cuando algo afecta a más de una feature, fija una regla o descarta parte del alcance, se anota en la
sección «Decisiones para registrar» del MVP, con las alternativas que se discutieron y por qué se
descartaron. Al cerrar cada versión, la skill `decisions-record` propone cuáles pasan a `ADR-NNN` y JP
confirma. Cada ADR cita su origen (`MVP<NN> v<N> · D-NN`) y la hora en que se registró; las que no pasan a
ADR quedan en «Decisiones no registradas», con su razón. Antes de escribir specs, `mvp-to-specs` comprueba
que no falte ninguna.

| ID | Decisión | Estado | Origen | Registrada |
|---|---|---|---|---|
| [ADR-001](decisions/0001-opcionales-dashboard-y-reasignacion.md) | Los opcionales son el dashboard de métricas y la reasignación; se descartan los otros seis y la prioridad | Aceptada | MVP01 v1 · D-01, D-02, D-03, D-04, D-05, D-06, D-09 | 2026-12-16 19:14 |
| [ADR-002](decisions/0002-autenticacion-simulada-y-dos-perfiles.md) | La autenticación es simulada con «Entrar como» y hay dos perfiles: solicitante y agente | Aceptada | MVP01 v1 · D-08, D-12 | 2026-12-16 19:14 |
| [ADR-003](decisions/0003-maquina-de-estados-del-ticket.md) | Máquina de estados del ticket: cinco estados, un solo workflow, responsable separado del estado | Aceptada | MVP01 v1 · D-13, D-14, D-15 | 2026-12-16 19:14 |
| [ADR-004](decisions/0004-trazabilidad-con-eventos-inmutables.md) | La trazabilidad es un evento inmutable por acción, y el solicitante ve el historial de su ticket | Aceptada | MVP01 v1 · D-16 | 2026-12-16 19:14 |
| [ADR-005](decisions/0005-metricas-del-dashboard.md) | El dashboard cuenta abiertas, tomadas y sin tomar, y mide la demora desde la creación hasta la confirmación | Aceptada | MVP01 v1 · D-17, D-20, D-21 | 2026-12-16 19:14 |
| [ADR-006](decisions/0006-sesion-simulada-con-cookie.md) | La sesión simulada es una cookie `HttpOnly` con el id del usuario de ejemplo | Aceptada | Diseño de `mvp01-ola1-entrar-y-crear-ticket` · decisión 1 | 2026-12-16 19:55 |
| [ADR-007](decisions/0007-modelo-de-datos-ticket-y-eventos.md) | El modelo de datos son cuatro tablas `STRICT` con restricciones: `usuario`, `categoria`, `ticket` y `evento_ticket` | Aceptada | Diseño de `mvp01-ola1-entrar-y-crear-ticket` · decisiones 2, 3 y 9 | 2026-12-16 19:55 |
| [ADR-008](decisions/0008-nomenclatura-en-espanol-y-nulos-en-todas-las-capas.md) | Los identificadores van en español con una sola convención en todas las capas, y la API trata igual `null` y ausente y nunca acepta textos vacíos | Aceptada | Diseño de `mvp01-ola1-entrar-y-crear-ticket` · decisión 8 | 2026-12-16 19:53 |
| [ADR-009](decisions/0009-correlacion-de-requests-y-cache-de-catalogos.md) | Correlación de requests con `X-Request-Id` y `usuario.id` en logs de error, y `staleTime` de 5 min en catálogos del front | Aceptada | Revisión de `mvp01-ola1-entrar-y-crear-ticket` | 2026-12-16 22:56 |

### Decisiones no registradas

| Origen | Decisión | Por qué no pasa a ADR | Registrada |
|---|---|---|---|
| MVP01 v1 · D-07 | Tercer perfil de jefatura de soporte | Reemplazada por D-12 (ADR-002) | 2026-12-16 19:14 |
| MVP01 v1 · D-10 | La adopción (tickets en el Service Desk frente a correo y planilla) es una métrica del canvas MVP, contada fuera del producto | Vive en el MVP y en las specs; no cambia reglas transversales | 2026-12-16 19:14 |
| MVP01 v1 · D-11 | Reasignan el agente (sus tickets) y la jefatura (cualquiera) | Reemplazada por D-13 (ADR-003) | 2026-12-16 19:14 |
| MVP01 v1 · D-18 | La cola muestra todos los tickets, ordenada por estado y antigüedad, con el responsable a la vista; sin búsqueda ni filtros | Vive en el MVP y en las specs; no cambia reglas transversales | 2026-12-16 19:14 |
| MVP01 v1 · D-19 | Se descarta «Mis tickets asignados» del agente: la cola con el responsable lo cubre | Vive en el MVP y en las specs; no cambia reglas transversales | 2026-12-16 19:14 |
| MVP01 v1 · D-22 | Todo el producto (olas 1 a 6) es el MVP; las olas fijan el orden de construcción; lo que no alcance se corta por olas completas y queda como deuda | Vive en el MVP y en las specs; no cambia reglas transversales | 2026-12-16 19:14 |
| MVP01 v1 · D-23 | Plan de recorte: con la mitad del tiempo sale F-14 «Ir a los tickets» | Vive en el MVP y en las specs; no cambia reglas transversales | 2026-12-16 19:14 |
| MVP01 v1 · C-01 | F-01 «Entrar como» y F-02 «Crear» van en la misma ola 1 aunque F-02 depende de F-01: es una excepción declarada a la regla 6 del secuenciador | Contradicción del secuenciador que JP resolvió como excepción declarada; no cambia reglas transversales | 2026-12-16 19:14 |
| MVP01 v1 · C-02 | D-23 es un plan de contingencia, no un corte dentro de una ola: no contradice el corte por olas completas de D-22 | Contradicción del secuenciador que JP aclaró; no cambia reglas transversales | 2026-12-16 19:14 |

## Lo que pide el enunciado

### Modelo de datos y por qué

Cuatro tablas: **`usuario`** (los usuarios de ejemplo con su perfil), **`categoria`** (el catálogo de
siete categorías con su tipo ITIL y su plantilla), **`ticket`** (el estado actual: categoría, estado,
solicitante y responsable) y **`evento_ticket`** (un registro inmutable por acción: quién, cuándo, qué
acción, estado y responsable antes y después, nota o motivo). El ticket guarda su estado actual para que
la cola y los conteos sean una consulta indexada; el historial y la demora salen de los eventos. Las
tablas son `STRICT` y cada regla que se puede expresar en la base (largos, estados, responsable
obligatorio en curso, eventos que no se modifican) está también ahí, además del dominio. Detalle:
[ADR-007](decisions/0007-modelo-de-datos-ticket-y-eventos.md). Nombres, nulos y vacíos:
[ADR-008](decisions/0008-nomenclatura-en-espanol-y-nulos-en-todas-las-capas.md). Sesión simulada:
[ADR-006](decisions/0006-sesion-simulada-con-cookie.md).

### Máquina de estados del ticket y por qué esos estados

Cinco estados en un solo workflow para incidentes y solicitudes: **Abierto**, **En progreso**,
**Esperando confirmación**, **Cerrado** y **Cancelado** (los dos últimos, finales). Es el patrón común de
las herramientas ITSM revisadas (abierto → resuelto → confirmado → cerrado, más cancelado; INV-001 §1).
La confirmación del solicitante existe porque, sin ella, «resuelto» lo declara solo el agente, y sin
comentarios rechazar es el único canal de vuelta del solicitante. El responsable es una dimensión aparte
del estado. Quedan fuera los estados de espera, «Nuevo», «Asignado» y «Reabierto», cada uno con su razón.
Detalle, transiciones y quién ejecuta cada acción: [ADR-003](decisions/0003-maquina-de-estados-del-ticket.md).
La trazabilidad de cada transición: [ADR-004](decisions/0004-trazabilidad-con-eventos-inmutables.md).

### Alcance opcional: qué se eligió, qué se dejó fuera y con qué criterio

Criterio: el problema del contexto es que nadie sabe cuántas solicitudes hay abiertas, cuánto demoran ni
quién las tiene. Se eligen los dos opcionales que atacan directo esas preguntas: el **dashboard de
métricas** y la **reasignación**. Se descartan SLA por prioridad, comentarios, adjuntos, notificaciones,
búsqueda y filtros, y categorización automática, cada uno con su razón; también queda fuera la prioridad
del ticket. Detalle: [ADR-001](decisions/0001-opcionales-dashboard-y-reasignacion.md). Qué mide el
dashboard: [ADR-005](decisions/0005-metricas-del-dashboard.md).

### Escala: qué se rompería o rediseñaría con 50.000 tickets/mes y 5 áreas de soporte

Según [INV-002](research/INV-002-volumen-y-peaks.md) y [INV-006](research/INV-006-alta-concurrencia-workers-d1-y-sre.md), pasar de ~1.100 a 50.000 tickets/mes (~0,2 tickets/s en peak, ~3,6M eventos/año) y sumar 5 áreas de soporte no rompe la escritura aislada, pero sí exige rediseñar:

1. **Contención en el hilo único de D1 (lecturas analíticas vs. operación):** cada base D1 corre sobre un Durable Object *single-threaded* (una query a la vez). Calcular métricas del dashboard recorriendo `evento_ticket` en vivo (ADR-005) degradaría la cola de D1 y generaría errores `overloaded`. **Rediseño:** preagregar métricas (tablas resumen actualizadas en el mismo `batch()` o por cron/cola) y activar **D1 Read Replication con Sessions API (`withSession()`)** para descargar lecturas.
2. **Modelo multiárea y aislamiento de datos:** hoy `categoria` y `ticket` asumen un solo equipo de TI (S-03). **Rediseño:** agregar entidad `area` y `area_id` en `categoria` (y/o `ticket`), pertenencia de agentes a áreas en `identidad` y filtros por área en la cola y el dashboard. Si el volumen sigue creciendo, particionar (sharding) una base D1 por área.
3. **Paginación y consulta de la cola:** listar todos los tickets o paginar con `OFFSET` degrada $O(N)$ y duplica/salta filas bajo inserciones concurrentes. **Rediseño:** paginación por cursor (*keyset* por `(creado_en, id)`) con `limit` máximo acotado, más búsqueda/filtros indexados.
4. **Doble round-trip entre `tickets` e `identidad`:** hoy `tickets` resuelve nombres pidiendo a `identidad` por su API pública para respetar aislamiento de módulos (ADR-007). A alta concurrencia de lectura, evaluar caché en memoria/borde de `UsuarioResumen` o una vista/read-model desnormalizado para la cola.
5. **Protección ante picos y fallos en cascada:** agregar *rate limiting* en el borde (Cloudflare WAF / Rate Limiting), límites explícitos de payload (`max_body_size`), *load shedding* (`429`/`503` con `Retry-After`) y *retry budgets* con backoff + *jitter* en el cliente.
6. **Observabilidad de Golden Signals y despliegues sin caída:** sumar logging estructurado de latencia por request (`http.server.request.duration`) exportado por OTLP para medir p95/p99 y SLOs, más migraciones *expand-and-contract* compatibles con despliegues graduales.

### Deuda técnica asumida

Decisiones conscientes para respetar el tiempo acotado del ejercicio y la carga real de la v1 (~1.100 tickets/mes; ver [INV-006](research/INV-006-alta-concurrencia-workers-d1-y-sre.md)):

- **Autenticación simulada sin firma ni contraseñas (ADR-002, ADR-006):** suficiente para demostrar perfiles y permisos; reemplazarla por SSO/OIDC afecta solo al módulo `identidad`.
- **Sin `Idempotency-Key` en mutaciones:** un reintento de red o doble clic en `POST /api/tickets` podría crear un ticket duplicado; en la v1 se mitiga en el botón del front (deshabilitado mientras envía) y queda como mejora de API.
- **Sin *rate limiting*, *load shedding* ni `max_body_size` explícito:** aceptable para ~800 usuarios internos en v1; obligatorio antes de exponer a mayor carga.
- **Sin logging de latencia por request (Golden Signals) ni trazabilidad W3C (`traceparent`):** en v1 se incorpora `X-Request-Id` y `usuario.id` en errores ([ADR-009](decisions/0009-correlacion-de-requests-y-cache-de-catalogos.md)), dejando métricas de latencia y exportación OTLP para después.
- **`exception.message` sin sanitizador dedicado:** [ADR-ST-010](decisions/starter/0010-contrato-openapi-errores-rfc9457-y-excepciones-otel.md) advierte que puede traer datos sensibles; hoy solo se trunca a 4000 caracteres en `plataforma/registro.py`. En v1 no se manejan contraseñas ni secretos de usuario.
- **Métricas en vivo sobre `evento_ticket` y listados sin paginación *keyset*:** válido hasta ~79.000 eventos/año de la v1 ([INV-002](research/INV-002-volumen-y-peaks.md)), no para 50.000 tickets/mes.
- **Tipos TypeScript escritos a mano en ola 1 y falta de `docs/DESIGN-SYSTEM.md`:** en la ola 1 son tres esquemas (se evalúa generador desde `docs/openapi.json` en la ola 2) y el estilo toma tokens de Carbon v11 desde el prototipo.
- **Choque de idioma con `10-starter.md` (ADR-008):** los identificadores van en español; queda pendiente ajustar la regla en `mvp-starter-python`.

## Supuestos

Lo que el enunciado no dice y se decidió suponer.

| ID | Supuesto | Por qué | Origen |
|---|---|---|---|
| S-01 | La aplicación es web y pensada para escritorio | El enunciado no define el soporte; el uso es en oficina | [Supuestos de JP](ejercicio_tecnico.md#supuestos-de-jp-para-el-mvp-agregados-no-son-parte-del-pdf) |
| S-02 | El stack es el del starter: FastAPI y React + TypeScript en un Worker de Cloudflare con D1 | Ya está decidido y probado como trabajo previo | [Supuestos de JP](ejercicio_tecnico.md#supuestos-de-jp-para-el-mvp-agregados-no-son-parte-del-pdf); ADR-ST-007 |
| S-03 | Es una mesa de ayuda interna de TI con prácticas ITIL; la v1 cubre incidentes y solicitudes de servicio, no problemas ni cambios | «Gestión de solicitudes de soporte» de una organización; problemas y cambios son procesos internos del equipo | [Supuestos de JP](ejercicio_tecnico.md#supuestos-de-jp-para-el-mvp-agregados-no-son-parte-del-pdf); INV-001 §2 y §4 |
| S-04 | El solicitante elige una categoría en su lenguaje, el tipo ITIL se deriva de ella y cada categoría precarga una descripción por defecto; catálogo inicial de 7 categorías | Así lo hacen las herramientas ITSM revisadas; lo que cambia por categoría son guías, no campos | [Supuestos de JP](ejercicio_tecnico.md#supuestos-de-jp-para-el-mvp-agregados-no-son-parte-del-pdf); INV-001 §2 a §4 |
| S-05 | La descripción del ticket trae lo necesario para resolverlo | Por eso no hay estado de espera por información del solicitante | [Supuestos de JP](ejercicio_tecnico.md#supuestos-de-jp-para-el-mvp-agregados-no-son-parte-del-pdf) |
| S-06 | «Agente» es una persona con rol de agente de soporte, no un agente de IA | El enunciado le da un perfil con vista propia | [Supuestos de JP](ejercicio_tecnico.md#supuestos-de-jp-para-el-mvp-agregados-no-son-parte-del-pdf) |
| S-07 | La v1 se diseña para 1.100 tickets/mes; 50.000/mes es el escenario de escala | Techo de lo que generan unas 800 personas según benchmarks | [Supuestos de JP](ejercicio_tecnico.md#supuestos-de-jp-para-el-mvp-agregados-no-son-parte-del-pdf); INV-002 §0 y §4 |
| S-08 | La interfaz sigue los patrones de las herramientas ITSM con los valores de Carbon v11 (Apache 2.0) | No inventar estilo y poder usarlo en un repo público | [Supuestos de JP](ejercicio_tecnico.md#supuestos-de-jp-para-el-mvp-agregados-no-son-parte-del-pdf); INV-004 §3 |
| S-09 | Los opcionales son el dashboard de métricas y la reasignación; se descartan los otros seis | Atacan directo las tres preguntas del contexto | [Supuestos de JP](ejercicio_tecnico.md#supuestos-de-jp-para-el-mvp-agregados-no-son-parte-del-pdf); ADR-001 |

## Investigaciones

Hallazgos que informan decisiones; no son decisiones (plantilla en `docs/research/plantilla-inv.md`). INV-001 a INV-004 son trabajo previo, hechas antes del reloj.

| ID | Pregunta | Informa a |
|---|---|---|
| [INV-001](research/INV-001-benchmark-itsm-estados-campos-categorias.md) | ¿Qué estados, categorías y campos usan las herramientas ITSM de referencia, y qué mínimo aplica a una v1? | Estados, categorías y campos del ticket |
| [INV-002](research/INV-002-volumen-y-peaks.md) | ¿Qué carga tendrá la v1 y qué significa en números el escenario de 50.000 tickets/mes? | Supuestos de volumen; escala |
| [INV-003](research/INV-003-maquina-de-estados-como-aplicarla.md) | ¿Cómo se lleva a la práctica una máquina de estados (validaciones, eventos, métricas)? | Máquina de estados; trazabilidad |
| [INV-004](research/INV-004-seleccion-design-system.md) | ¿De qué sistema de diseño se toman el estilo y los patrones, con licencia compatible con un repo público? | Estilo de la interfaz |
| [INV-005](research/INV-005-nulos-y-vacios-en-apis.md) | ¿Hay un estándar para manejar nulos, campos ausentes y strings vacíos en una API JSON? | ADR-008: nulos y vacíos en la API |
| [INV-006](research/INV-006-alta-concurrencia-workers-d1-y-sre.md) | ¿Qué prácticas de alta concurrencia y límites de Workers/D1 faltan evaluar para escalar el Service Desk? | ADR-009; Escala y Deuda técnica en `DECISIONS.md` |

## Decisiones del starter

Vienen de [`mvp-starter-python`](https://github.com/nancucheo/mvp-starter-python). Un producto no las
modifica: si una decisión del producto choca con una, se detiene y se discute (ADR-ST-001).

| ID | Decisión | Estado | Área |
|---|---|---|---|
| [ADR-ST-001](decisions/starter/0001-decisiones-en-archivos-madr-y-dos-niveles.md) | Cada decisión vive en su archivo con formato MADR; `DECISIONS.md` es el índice; las del starter y las del producto se distinguen por prefijo | Aceptada | Proceso |
| [ADR-ST-002](decisions/starter/0002-commits-conventional-con-assisted-by.md) | Los commits siguen Conventional Commits 1.0.0 con footers `Refs` y `Assisted-by` | Aceptada | Proceso |
| [ADR-ST-003](decisions/starter/0003-ai-usage-con-registro-en-vivo.md) | `AI-USAGE.md` responde las preguntas sobre el uso de IA y lleva un registro en vivo | Aceptada | Proceso |
| [ADR-ST-004](decisions/starter/0004-rulesync-y-openspec.md) | Las reglas para agentes se gestionan con rulesync y el desarrollo con OpenSpec | Aceptada | Herramientas |
| [ADR-ST-005](decisions/starter/0005-pr-abierto-por-el-agente-con-plantilla.md) | Los PR los abre el agente con la plantilla del repo y un título en Conventional Commits; el merge es de JP | Aceptada | Proceso |
| [ADR-ST-006](decisions/starter/0006-override-de-skills-por-vulnerabilidad-de-tar.md) | Se fuerza `skills` 1.11.0 con un override de npm hasta que OpenSpec corrija su dependencia vulnerable de `tar` | Aceptada | Proceso |
| [ADR-ST-007](decisions/starter/0007-stack-python-react-en-un-worker-de-cloudflare.md) | El stack es FastAPI (Python) y React (Vite) en un solo Worker de Cloudflare, con D1 | Aceptada | Arquitectura |
| [ADR-ST-008](decisions/starter/0008-desarrollo-local-en-docker-compose.md) | Todo el desarrollo local corre en Docker Compose y emula el Worker y D1 con `pywrangler dev` | Aceptada | Proceso |
| [ADR-ST-009](decisions/starter/0009-herramientas-de-calidad-seguridad-y-despliegue.md) | Las herramientas de calidad, seguridad y despliegue vienen preparadas, y lo que obliga vive en el CI | Aceptada | Proceso |
| [ADR-ST-010](decisions/starter/0010-contrato-openapi-errores-rfc9457-y-excepciones-otel.md) | El contrato de la API es OpenAPI 3.1; los errores siguen RFC 9457 y las excepciones se registran con OpenTelemetry | Aceptada | Arquitectura |
| [ADR-ST-011](decisions/starter/0011-estrategia-de-pruebas.md) | El arnés de pruebas: aceptación en Gherkin antes del código, reloj inyectado, matriz de permisos y seguridad desde el contrato, todo en el CI | Aceptada | Proceso |
| [ADR-ST-012](decisions/starter/0012-monolito-modular-con-limites-verificados.md) | El código es un monolito modular, un módulo por capacidad del negocio, con límites que verifican import-linter y oxlint | Aceptada | Arquitectura |
| [ADR-ST-013](decisions/starter/0013-asincronia-y-acceso-a-datos-con-repositorio.md) | El código es asíncrono de punta a punta y cada módulo accede a D1 con un repositorio que implementa un puerto del dominio | Aceptada | Arquitectura |
| [ADR-ST-014](decisions/starter/0014-fechas-en-iso-8601-utc.md) | Las fechas de la API van en ISO 8601 (perfil RFC 3339), en UTC con «Z» | Aceptada | Arquitectura |
| [ADR-ST-015](decisions/starter/0015-healthchecks-livez-y-readyz.md) | La API expone `/api/livez` y `/api/readyz` en formato `application/health+json`, y el front se verifica con un smoke E2E | Aceptada | Arquitectura |
| [ADR-ST-016](decisions/starter/0016-tanstack-query-para-los-datos-del-front.md) | El front maneja los datos de la API con TanStack Query | Aceptada | Arquitectura |
| [ADR-ST-017](decisions/starter/0017-starter-skills-tools-y-producto.md) | El trabajo se reparte en tres repos: este starter, `skills-tools` y el producto; las reglas se combinan en capas y las skills de producto se instalan fijadas a un tag | Aceptada | Proceso |
