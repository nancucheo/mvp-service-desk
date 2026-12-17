# AI-USAGE

Cómo se usó la IA en este proyecto (ADR-ST-003): una sección por pregunta y un registro que se llena
durante el trabajo. Autor: JP.

Las filas y los puntos que redacta la IA son propuestas hasta que JP los confirma. Lo marcado
**[JP completa]** no está escrito en ningún archivo del repositorio y solo JP puede contarlo.

<!-- Si el proyecto trae sus propias preguntas (por ejemplo, un enunciado), reemplaza las cinco de abajo
     por las suyas, en su orden. -->

## 1. Herramientas de IA

| Herramienta | Modelo | Para qué se usó |
|---|---|---|
| Claude (chat) | Claude Opus 5.5 | Guía de arranque (GitHub, Cloudflare, Docker), redacción de reglas de producto (`20-producto.md`), skill `decisions-record`, supuestos del MVP, contraste con investigaciones previas y revisión de `README.md` y `DECISIONS.md` |
| Claude Code (terminal) | `claude-opus-5-5` | Facilitación del Lean Inception (`mvp-lean-inception`), registro de `ADR-001` a `ADR-008` (`decisions-record`), plan de 6 olas y specs/diseño/tareas de la ola 1 (`mvp-to-specs`), e investigación `INV-005` con búsqueda web y Context7 |
| Antigravity (`agy`) | Gemini 4 Neon (y `[Pendiente: modelo de agy]` en prototipo v1) | Prototipo navegable v1 en HTML (`mvp-prototype`), revisión técnica e investigación `INV-006`, `ADR-009`, secciones de Escala y Deuda técnica en `DECISIONS.md`, e implementación, verificación (`make lint test acceptance`) y archivo de las olas 1, 2 y 3 (`openspec-apply-change`) |

## 2. Cómo se estructuró el contexto y las reglas

- **Reglas en capas con `rulesync` (`ADR-ST-004`, `ADR-ST-017`):** `10-starter.md` fija las reglas del arnés (monolito modular, límites verificados por linter, errores RFC 9457, fechas ISO 8601, reloj inyectado, consultas a Context7 y commits convencionales) y `20-producto.md` agrega las reglas del dominio Service Desk (alcance del enunciado, glosario, máquina de estados, eventos inmutables y métricas). `npm run skills:generate` compila esas fuentes hacia `CLAUDE.md`, `AGENTS.md`, skills y MCP, y `npm run skills:check` verifica en CI que no diverjan.
- **Fuentes de verdad jerarquizadas:** enunciado (`docs/ejercicio_tecnico.md`), decisiones aceptadas (`docs/DECISIONS.md` y `ADR-001`–`ADR-009`), investigaciones (`docs/research/INV-001`–`INV-006`), definición del MVP y prototipo (`docs/mvps/MVP01-tickets-de-soporte/`) y comportamiento vigente en OpenSpec (`openspec/specs/`).
- **Flujo guiado por skills:** `mvp-lean-inception` → `mvp-prototype` → `decisions-record` → `mvp-to-specs` → `openspec-apply-change` (con `dev-backend-python` y `dev-frontend-react`) → `open-pr`.

## 3. Qué se delegó completo al agente

- Construcción del prototipo navegable v1 en HTML de baja fidelidad (`mvp-prototype`), una vez fijados los journeys prioritarios (J-05, J-04 y J-01) y el nivel de fidelidad.
- Redacción y sincronización de supuestos (`S-01` a `S-09`), convenciones de dominio en `20-producto.md` y documentación de escala/deuda técnica a partir de `INV-002` e `INV-006`.
- Implementación end-to-end de las olas 1, 2 y 3 (migraciones D1, dominio, repositorios, endpoints FastAPI, frontend React + TanStack Query, pruebas unitarias y de aceptación en Gherkin), ejecución de `make lint test acceptance` y archivo de los changes en OpenSpec.
- Preparación y apertura de PRs con la skill `open-pr`.

## 4. Dónde intervino JP y por qué

- **Infraestructura, seguridad y control de merge:** creación del repositorio, ruleset de `main`, recursos en Cloudflare (D1, tokens), `.dev.vars`, aprobación de decisiones y merge exclusivo de PRs.
- **Decisiones de producto y alcance:** transcripción del enunciado, elección de los dos opcionales (dashboard de métricas y reasignación) y justificación de los seis descartes, simplificación de la máquina de estados (dos perfiles, cualquier agente actúa, `Abierto` con responsable opcional), catálogo de 7 categorías con plantillas y supuestos (`S-01` a `S-09`).
- **Calidad técnica y arquitectura:** exigió tipos y restricciones explícitas en D1 (`STRICT` y `CHECK`), definió la convención de nombres en español y tratamiento de nulos (`ADR-008`, `INV-005`), pidió evaluar observabilidad/OTel y alta concurrencia (`INV-006`, `ADR-009`) y validó la aplicación funcionando en local antes de avanzar a las olas 2 y 3.
- **Gestión del timebox:** extendió el bloque de 4 a 5 horas (dentro del rango del enunciado) para entregar código funcional verificado, priorizó cortar por olas completas (olas 1 a 3 en verde) y definió el cierre para el PR final.

## 5. Qué salida del agente se rechazó y por qué

| Salida | Por qué se rechazó | Qué se hizo |
|---|---|---|
| Primer modelo de datos de la ola 1, con todos los campos `TEXT` sin límites ni restricciones (Claude Code · `claude-opus-5-5`, 19:36) | JP: los campos no expresaban qué dato guardan ni sus límites | Se rehízo con tablas `STRICT`, largos, valores permitidos, formato de fecha y reglas entre columnas como restricciones con nombre (`ADR-007`), y una convención de nombres (`ADR-008`) |
| Tercer perfil de jefatura de soporte y reasignación limitada solo a los propios tickets del agente (Claude Code · `mvp-lean-inception`, 18:32–19:09) | Agregaba un rol extra y fricción operativa innecesaria para la v1 | Se mantuvieron solo dos perfiles (solicitante y agente) y cualquier agente puede operar y reasignar tickets no finales (`ADR-002`, `ADR-003`) |
| Selector de período en el dashboard del prototipo v1 (Antigravity · `mvp-prototype`, 19:11–19:27) | Venía de una investigación previa pero quedaba fuera del alcance del MVP v1 | Se quitó del prototipo y quedó registrado como aprendizaje candidato fuera de v1 |

## Registro

| Hora | Tarea | Herramienta y modelo | Delegado / asistido | Dónde intervino JP | Qué rechazó y por qué | Commit |
|---|---|---|---|---|---|---|
| 10:28 | 0.2 Crear `mvp-service-desk` desde la plantilla y clonarlo; CI y Seguridad en verde | GitHub | Manual (JP) | Todo el paso | — | `cbd3712` |
| 10:30 | 0.1 Inicio del reloj | — | Manual (JP) | — | — | — |
| 10:31 | 0.4 (parte) `make renombrar NOMBRE=mvp-service-desk TITULO="Service Desk"` | Makefile del starter | Manual (JP) | Todo el paso | — | `dd2d999` |
| 10:36–10:54 | 0.3 GitHub (ruleset `proteccion-main` con solo rebase, CodeQL, secret scanning y push protection) y Cloudflare (D1, token, environment `production`) | GitHub, Cloudflare; guía de Claude Opus 5.5 | Manual (JP), asistido | Todo el paso | — | `dd2d999` (`database_id`) |
| 10:55–11:10 | 0.4 `.dev.vars`, `npm ci`, `make up`, `make lint test acceptance` en verde (13 pruebas, 3 de aceptación y 1 omitida: la matriz espera la sesión) y commit del renombrado | Docker, make; guía de Claude Opus 5.5 | Manual (JP), asistido | Todo el paso | — | `dd2d999` |
| 11:10–16:20 | **Pausa:** se agotó la ventana de tokens de Claude | — | — | — | — | — |
| 16:20–16:26 | 0.4 (cierre) Revisión del log, formato de `wrangler.jsonc` y registro | Claude Opus 5.5 | Asistido | Pidió el commit `style` | — | `41f0fc6`, `2a33752` |
| 16:27–16:36 | 0.5 Tag `v1.0.0` del starter (sobre `df03e1f`) y README con el punto de partida | GitHub; Claude Opus 5.5 | Asistido: Claude redactó el README, JP lo revisó | Creó el tag; revisó el README; pidió quitar del README las referencias a archivos y pasos que no existen | — | `481a29e` |
| 16:36–16:50 | **Pausa:** comida | — | — | — | — | — |
| 16:50–17:00 | 1.1 Declarar `skills-tools@v1.0.0` en `rulesync.jsonc` | Claude Opus 5.5 | Asistido | Edición a mano; apagó el formateo al guardar del editor para JSON | — | este commit |
| 17:00–17:03 | 1.2 `skills:install` (3 skills de `skills-tools@v1.0.0`, `f94924d`), `skills:generate` y `skills:check` en verde | rulesync; Claude Opus 5.5 | Asistido | Corrió los comandos | — | este commit |
| 17:04–17:18 | 1.3 Commit con `rulesync.lock` y primer PR con la skill `open-pr` | Claude Opus 5.5 | Delegado: el agente verifica y redacta el PR con `open-pr` | Eligió que el agente llevara el PR; [Pendiente] | — | este commit |
| 17:18–17:34 | 1.3 (cierre) Merge del PR #1; diagnóstico del CI de `main` en rojo: Docker Hub devuelve 429 al runner al bajar `node:22-bookworm-slim` | Claude Opus 5.5 | Asistido | Activó el Dependency graph y relanzó el check; mergeó; decidió seguir sin resolver el 429 (deuda del starter) | — | `3490529` |
| 17:34–17:42 | 1.4 Skill `decisions-record` (registra las decisiones del MVP o de un change en `DECISIONS.md`, con origen y hora de Chile) y parte de producto de `DECISIONS.md` («Cómo se tomaron estas decisiones», índice con «Registrada», «Decisiones no registradas») | Claude Opus 5.5 | Asistido: Claude redactó la skill y la sección, JP las revisó y las escribió | Mantuvo las dos entradas de la skill (MVP y diseño de un change) | — | [Pendiente] |
| 17:48–17:50 | 2.1 Transcripción fiel del enunciado (PDF de 1 página) en `docs/ejercicio_tecnico.md` y enlace desde el README | — | Manual (JP) | Todo el paso | — | [Pendiente] |
| 17:52–17:56 | 2.2 Reglas del producto (`20-producto.md`, combinadas con las del starter) y secciones del enunciado, supuestos e investigaciones en `DECISIONS.md` | Claude Opus 5.5 | Asistido: Claude redactó, JP revisó y escribió | reemplazo las por defecto efocadas en el nuevo mvp | — | [Pendiente] |
| 18:08–18:16 | Traer INV-001 a INV-004 como trabajo previo, con su fecha original; quitarles las citas a decisiones del proyecto anterior; INV-005 queda fuera | Claude Opus 5.5 | Asistido: JP copió, Claude limpió las citas | Decidió traerlas en vez de rehacerlas y dejar fuera INV-005 | — | [Pendiente] |
| 18:22–18:31 | Supuestos de JP para el MVP al final del enunciado, separados del PDF, a partir de INV-001, INV-002 e INV-004 y de las categorías del proyecto de ensayo | Claude Opus 5.5 | Asistido: Claude redactó a partir de las investigaciones; JP eligió y ajustó | Escribió sus dos supuestos (web de escritorio, stack); pidió buscar las categorías en el proyecto anterior y sumar la descripción por defecto de cada categoría | — | [Pendiente] |
| 19:07 | **Decisión de tiempo:** a las 3 h 12 min de reloj, JP extiende el timebox de 4 a 5 h, dentro del rango que sugiere el enunciado (4 a 5 h), para que entre al menos una ola de código. Nuevo cierre estimado: 20:54, con la fase 6 desde las 20:24 | Claude Opus 5.5 | Asistido | Decidió extender (alternativa descartada: cortar a las 4 h sin código de producto) | — | — |
| 18:32–19:09 | 2.3 MVP01 v1 con `mvp-lean-inception` (23 decisiones para registrar, 14 features, 6 olas), cerrado | Claude Code (terminal) con `mvp-lean-inception`; Claude Opus 5.5 en el chat para contrastar con las decisiones del proyecto anterior | Asistido: la skill facilitó y propuso; JP decidió cada actividad | Ajustó la máquina de estados (cualquier agente actúa, sin perfil de jefatura, Abierto con responsable opcional), la cola (todos los tickets), sacó F-08, definió la demora y eligió que el MVP sea las 6 olas; pidió cerrar sin revisar el canvas por tiempo | Rechazó el perfil de jefatura y la reasignación limitada a sus tickets que propuso la skill | [Pendiente] |
| 18:40–18:41 | Supuesto de opcionales en el enunciado: dashboard de métricas y reasignación, y los seis descartados con su razón | Claude Opus 5.5 | Asistido: Claude lo escribió como parte de los supuestos de JP para el MVP | Pidió sumar los descartes; eligió los dos opcionales | — | `361f6e6` |
| 19:14 | Registrar las decisiones de MVP01 v1 en 5 ADR con `decisions-record` | Claude Code · claude-opus-5-5 | Asistido | Agrupó las decisiones en 5 ADR, eligió las no registradas y resolvió C-01 y C-02 | — | `c956fd2` |
| 19:23–19:27 | 3.1 (revisión) y 3.2–3.3: verificar que las 23 decisiones estén en `DECISIONS.md` (se explicitó el rango D-01 a D-06), supuestos S-01 a S-09 y convenciones de dominio en `20-producto.md` | Claude Opus 5.5 | Delegado: Claude escribió y regeneró las reglas; JP revisó | Aprobó el plan | — | [Pendiente] |
| 19:11–19:27 | 2.5 Prototipo v1 en HTML de baja fidelidad (J-05, J-04 y J-01; portada con «Entrar como»), en paralelo con el registro de decisiones | Antigravity (agy) con `mvp-prototype`, modelo [Pendiente: modelo de agy] | Delegado: el agente armó las pantallas; JP fijó prioridades y fidelidad | Priorizó J-05, J-04 y J-01, omitió J-03, dejó el dashboard sin período y pidió no detenerse entre journeys | Rechazó el selector de período que traía la investigación previa: está fuera del MVP v1; queda como aprendizaje candidato | [Pendiente] |
| 19:28–19:34 | 4.1 Plan de changes de las 6 olas y change de la ola 1 (`mvp01-ola1-entrar-y-crear-ticket`: propuesta, specs `acceso-simulado` y `creacion-de-tickets`, diseño y tareas) con `mvp-to-specs`; `validate --strict` en verde | Claude Code (terminal) con `mvp-to-specs` · claude-opus-5-5 | Asistido: Claude escribió el plan y el change; JP fijó el alcance | Pidió solo el plan de las 6 olas y el change completo de la ola 1, con `design.md` y `tasks.md` aunque la skill no los escribe; dejó la demora por período como deuda; pidió preguntar solo lo que bloquee | — | `1737ec3` |
| 19:34–19:53 | 4.2 Revisión del diseño de la ola 1: modelo de datos, nomenclatura, monolito modular, contrato OpenAPI y nulos frente a vacíos; INV-005 (búsqueda de estándares) y ADR-008 con `decisions-record` | Claude Code (terminal) · claude-opus-5-5; búsqueda web y Context7 (D1, Pydantic) | Asistido: Claude propuso y buscó; JP decidió | Pidió ver el modelo de datos; pidió tipos y límites acordes a lo que se guarda; preguntó por un estándar de nombres y eligió español con un ADR aparte; pidió explicar los módulos y el contrato; pidió buscar un estándar de nulos y guardarlo como investigación enlazada al ADR | Rechazó el primer modelo de datos (todo `TEXT` sin restricciones): no expresaba qué guarda cada campo. Se rehízo con tablas `STRICT` y restricciones con nombre | `6cebc24` |
| 19:53–19:59 | 4.3 ADR-006 (sesión simulada con cookie) y ADR-007 (modelo de datos) con `decisions-record`; sección «Modelo de datos y por qué» de `DECISIONS.md`; commit del change y del registro de specs | Claude Code (terminal) con `decisions-record` · claude-opus-5-5 | Asistido: Claude redactó desde el diseño; JP confirmó | Confirmó registrar los dos ADR y pidió el commit para seguir el apply en otra sesión, con agy | — | `b9fde79`, `1737ec3` |
| 19:59–22:45 | **Pausa:** traslado de JP a su casa | — | — | — | — | — |
| 22:45–23:23 | 5.1 Revisión técnica de `mvp01-ola1-entrar-y-crear-ticket`, INV-006 (alta concurrencia D1/SRE), ADR-009 (`X-Request-Id`, `usuario.id` y caché de catálogos), secciones de Escala y Deuda técnica en `DECISIONS.md`, apply, prueba local y archivo de la ola 1 | Antigravity (agy), modelo Gemini 4 Neon | Asistido y delegado: el agente investigó, propuso ADR-009/INV-006 y aplicó las tareas; JP revisó, confirmó y probó en local | Pidió evaluar excepciones/OTel y prácticas de alta concurrencia; aprobó INV-006, ADR-009 y completar `DECISIONS.md`; validó la app en local antes de seguir | — | `bc05ab4` |
| 23:23–23:31 | 5.2 Ola 2 (`mvp01-ola2-cola-y-detalle`: cola de tickets F-06 y detalle con historial F-04), `make lint`/`test`/`acceptance` (33/33) y archivo | Antigravity (agy), modelo Gemini 4 Neon | Delegado: el agente propuso, implementó, verificó y archivó el change | Fijó el corte de tiempo (30 min) y eligió commitear ola 1 y avanzar directo con ola 2 | — | `9e839fb` |
| 23:31–23:39 | 5.3 Ola 3 (`mvp01-ola3-tomar-y-mis-tickets`: tomar un ticket F-07 con concurrencia optimista y Mis tickets F-03), `make lint`/`test`/`acceptance` (40/40) y archivo | Antigravity (agy), modelo Gemini 4 Neon | Delegado: el agente propuso, implementó, verificó y archivó el change | Priorizó meter la ola 3 antes de abrir el PR | — | `81a551d` |
| 23:52–23:55 | 6.1 Cierre de documentación: completar secciones 1–5 de `docs/AI-USAGE.md` y sección «Estado» de `README.md` | Antigravity (agy), modelo Gemini 4 Neon | Asistido: el agente redactó a partir del registro y el repo; JP revisa | Pidió cerrar ambos documentos en los últimos 5 min antes del envío | — | [Pendiente] |
