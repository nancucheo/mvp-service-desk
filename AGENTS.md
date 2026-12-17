# Reglas del starter

Proyecto creado desde `mvp-starter-python`: Python (FastAPI) y React + TypeScript en un Worker de
Cloudflare, con D1. Estas reglas valen para cualquier producto creado desde el starter. Las del producto
van en `.rulesync/rules/20-producto.md`, que rulesync combina con estas en `CLAUDE.md` y `AGENTS.md`
(ADR-ST-017). Este archivo se genera con rulesync: no lo edites a mano, y no edites `10-starter.md` desde
un producto.

## Idioma

- Escribe en español: documentos, mensajes de commit, comentarios y textos de la interfaz.
- Los identificadores del código y las palabras clave estructurales (OpenSpec `SHALL`/`MUST`, Gherkin
  `Given`/`When`/`Then`) van en inglés.

## Fuentes de verdad (léelas antes de proponer o escribir)

| Qué | Dónde |
|---|---|
| Decisiones | Índice en `docs/DECISIONS.md`. Del producto: `ADR-NNN` en `docs/decisions/`. Del starter: `ADR-ST-NNN` en `docs/decisions/starter/` (ADR-ST-001) |
| Alcance del producto | La última versión cerrada de `docs/mvps/MVP<NN>-…/MVP<NN>-…-v<N>.md` y su `prototipo-v<N>/README.md` |
| Comportamiento vigente | `openspec/specs/` |
| Investigaciones | `docs/research/INV-NNN-*.md` (hallazgos, no decisiones; plantilla en `docs/research/plantilla-inv.md`) |
| Estilo de la interfaz | `docs/DESIGN-SYSTEM.md`, si el producto lo define |

- Una decisión **Aceptada** es obligatoria: cumple sus «Reglas para agentes». Una **Propuesta** es
  contexto.
- Si una tarea choca con una decisión aceptada, detente y propone una decisión que la reemplace. Nunca la
  rompas en silencio. Los `ADR-ST-NNN` no se modifican desde un producto: si uno choca, avisa.

## Cómo se trabaja

- Todo cambio de producto pasa por un change de OpenSpec: propose → apply → verify → archive (ADR-ST-004).
- Las decisiones nuevas se escriben con `docs/decisions/adr-template.md` y se agregan al índice en el
  mismo commit (ADR-ST-001). Si el producto tiene una skill para registrarlas, úsala.
- Commits en Conventional Commits, con los footers `Refs: ADR-NNN` o `Refs: ADR-ST-NNN` y
  `Assisted-by: <herramienta>:<modelo>` (ADR-ST-002). En `Refs` van las decisiones que el cambio aplica o
  modifica, no todas las del área; si todavía no existe, escribe `[Pendiente]`.
- Trabaja en una rama y abre el PR con la skill `open-pr` (ADR-ST-005). Nunca hagas push a `main`, force push
  ni merge de PRs: el merge lo hace JP.
- No edites `.github/workflows/**`: si un cambio lo necesita, detente y avisa.
- No edites los archivos generados por rulesync (`CLAUDE.md`, `AGENTS.md`, `.claude/`, `.agents/`,
  `.codex/`, `.mcp.json`). Cambia la fuente en `.rulesync/` y corre `npm run skills:generate`.
- Antes de usar una API de una librería o plataforma (FastAPI, Pydantic, Workers, React, Vite, TanStack
  Query, Playwright, OpenSpec), consulta Context7: `resolve-library-id` y después `query-docs` con el
  parámetro `version` igual a la versión de `api/uv.lock` o `web/package-lock.json`. No inventes
  funciones ni opciones.
- Si Context7 no tiene esa versión (pasa con FastAPI y TanStack Query), dilo y verifica, en este orden:
  la skill oficial que trae el paquete (FastAPI: `fastapi/.agents/skills/fastapi/`) o los tipos
  instalados (`web/node_modules/<paquete>/**/*.d.ts`); el código instalado; y al final la documentación
  vigente, avisando que no es la de esa versión. Di siempre qué fuente usaste.
- Antes de escribir código, carga la skill `dev-backend-python` (para `api/`) o `dev-frontend-react` (para `web/`).
- Las skills de terceros se usan fijadas a una versión o commit y leídas antes; nunca la rama principal sin
  revisar. Las de `skills-tools` se instalan con `npx rulesync install` (fijadas a un tag en
  `rulesync.jsonc`); no subas `.rulesync/**/.curated/` (ADR-ST-017).
- No escribas en las skills `dev-*` nada específico de un producto: va en sus decisiones y en
  `20-producto.md` (ADR-ST-017).

## Seguridad

- Nunca escribas secretos, tokens ni claves en el repo. Los secretos locales van en `.dev.vars`, que no se
  versiona.
- No leas `.env*` ni `.dev.vars`: tienen secretos. Si una tarea los necesita, pídele a JP el dato puntual.
- No leas archivos fuera de este repositorio.
- No corras `npm audit fix --force` (ADR-ST-006).

## Honestidad

- No inventes datos, métricas ni resultados. Lo que no se sabe se marca como `[Pendiente]`.
- Si no pudiste verificar algo, dilo.

## Comandos

| Comando | Qué hace |
|---|---|
| `npm run skills:generate` | Genera reglas, skills, MCP y permisos de cada agente desde `.rulesync/` |
| `npm run skills:check` | Falla si lo generado no coincide con su fuente |
| `npm run specs:validate` | Valida en modo estricto los changes y specs de OpenSpec |
| `make up` / `make down` | Levanta o detiene la app en Docker (ADR-ST-008); no corras Python ni Node del proyecto fuera de Docker |
| `make test` | pytest dentro del contenedor `api` |
| `make lint` | ruff, mypy e import-linter en `api/`; oxlint y `tsc` en `web/` |
| `make format` | Aplica `ruff format` y `ruff check --fix` |
| `make acceptance` | Aceptación y E2E; un change: `make acceptance MARCAS=change-<nombre>` |
| `make seguridad` | Schemathesis y ZAP desde `docs/openapi.json` |
| `make openapi` | Regenera `docs/openapi.json`; córrelo y commitéalo cuando cambie una ruta o un modelo |
| `make renombrar NOMBRE=<nombre>` | Cambia el nombre del starter por el del producto (una vez, al crearlo) |

## Estructura del código (ADR-ST-012)

- Monolito modular: cada capacidad vive en `api/src/modulos/<modulo>/` y `web/src/features/<modulo>/`.
  Otro módulo se importa solo por su API pública (`__init__.py` o `index.ts`).
- Dentro de un módulo, las capas van `rutas` → `servicio` → `dominio`. El dominio es Python puro: no
  importa FastAPI, Starlette, `js` ni `workers` (ADR-ST-007).
- Lo transversal vive en `api/src/plataforma/`: errores RFC 9457 (ADR-ST-010), logs, encabezados y el reloj.
  `plataforma` no importa `modulos`; los routers se registran en `api/src/principal/`.
- La hora actual se obtiene del reloj inyectado (`plataforma/reloj.py`, `Depends(obtener_reloj)`), nunca
  de `datetime.now()` (ADR-ST-011).
- Todo I/O es asíncrono (`async def`, `asyncio.gather`); no hay hilos en Python Workers. Cada módulo
  accede a D1 con un repositorio que implementa un puerto del dominio (ADR-ST-013).
- Fechas de la API en ISO 8601, UTC con `Z` (ADR-ST-014). Healthchecks: `/api/livez` y `/api/readyz`
  (ADR-ST-015). Datos del front con TanStack Query (ADR-ST-016).
- import-linter (`make lint`) y oxlint verifican estos límites; no agregues excepciones para que pasen.

# Reglas del producto: Service Desk

Primera versión de un sistema de tickets para una organización de unas 800 personas que hoy gestiona sus
solicitudes de soporte por correo y planillas. El enunciado está en `docs/ejercicio_tecnico.md`: es la
entrada del MVP y no se modifica.

## Lo que fija el enunciado

- **Alcance mínimo:** un solicitante crea un ticket (título, descripción, categoría); un agente ve la cola,
  toma un ticket y cambia su estado; se sabe qué pasó con cada ticket y cuándo; hay al menos dos perfiles
  con vistas distintas (solicitante y agente).
- **Alcance opcional:** a lo más dos. Cada opcional que se descarta se explica en `docs/DECISIONS.md`.
- La autenticación puede ser simulada y el despliegue es opcional. No se evalúa el diseño visual: la
  interfaz tiene que ser funcional y clara.
- El tiempo es acotado: si algo no cabe, se deja fuera y se explica. No propongas trabajo que no salga del
  MVP vigente.

## Fuentes de verdad

Además de las del starter, el enunciado manda en alcance y entregables. Si el MVP o un ADR lo contradice,
detente y avisa.

## Decisiones del producto

- Se toman en el MVP y se registran con la skill `decisions-record`: cada una termina en
  `docs/DECISIONS.md` como `ADR-NNN` o como «no registrada», con su razón.
- `docs/DECISIONS.md` responde, en sus secciones, lo que pide el enunciado: modelo de datos, máquina de
  estados, opcionales descartados, escala y deuda técnica. Cuando un ADR decide algo de esos temas,
  enlázalo desde su sección.
- Los supuestos (`S-NN`) van en `docs/DECISIONS.md`: lo que el enunciado no dice y se decidió suponer.
- Los `ADR-ST-NNN` no se tocan. Si una decisión del producto choca con uno, detente y avisa.

## Marca

- Si la interfaz, los datos de ejemplo o los textos necesitan el nombre de una organización, usa
  **CoFake**.

## Convenciones de dominio

Se agregan a medida que los ADR las fijen.

- **Nombres:** usa los del glosario del MVP vigente: estados Abierto, En progreso, Esperando
  confirmación, Cerrado y Cancelado; acciones Crear, Tomar, Soltar, Reasignar, Resolver, Confirmar,
  Rechazar y Cancelar (ADR-003).
- **Transiciones y permisos:** se validan en el backend, en un solo lugar del dominio del ticket; la
  interfaz solo muestra las acciones permitidas (ADR-003).
- **Acción y evento juntos:** toda acción guarda el cambio del ticket y su evento en la misma operación;
  los eventos no se modifican ni se borran (ADR-004).
- **Quién ve qué:** el solicitante solo ve sus tickets y su historial; el dashboard es solo del perfil
  agente (ADR-002, ADR-004). Cada regla suma su fila a la matriz de permisos.
- **Métricas:** se calculan desde los eventos, no desde columnas del ticket (ADR-005).
- **Errores en OpenAPI:** toda ruta de `api/` que exija sesión o lance `HTTPException` (`401`, `403`,
  `404`, `409`) declara `responses=respuestas_problema(...)` de `plataforma/errores.py` y regenera
  `docs/openapi.json` con `make openapi` (ADR-ST-010).
- **Textos obligatorios en la API:** usa `texto_obligatorio(largo_max)` de `plataforma/esquemas.py`
  (`strip_whitespace=True`, `min_length=1` y `pattern=r"\S"`) para que el JSON Schema en OpenAPI
  coincida con la validación en runtime y no dispare `ST202` en Schemathesis (ADR-008, ADR-ST-010).
- **Validación de contrato antes de PR:** siempre que cambie `docs/openapi.json`, corre `make seguridad`
  (o Schemathesis contra `/repo/docs/openapi.json`) antes de abrir o subir el PR.
