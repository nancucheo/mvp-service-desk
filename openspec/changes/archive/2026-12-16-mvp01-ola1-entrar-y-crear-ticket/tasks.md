# Tasks

Orden: primero el núcleo (sesión y crear por la API), después la interfaz (D-22). Cada grupo nombra la
skill que aplica.

## 1. Aceptación y permisos, antes del código (ADR-ST-011)

- [x] 1.1 Escribir `tests/aceptacion/acceso-simulado.feature` con un escenario por cada Scenario de
  `specs/acceso-simulado/spec.md`, con etiquetas `@F-01`, `@O-01`, `@CP-NN` y
  `@change-mvp01-ola1-entrar-y-crear-ticket`; verificar que `make acceptance
  MARCAS=change-mvp01-ola1-entrar-y-crear-ticket` los descubre y fallan.
- [x] 1.2 Escribir `tests/aceptacion/creacion-de-tickets.feature` con un escenario por cada Scenario de
  `specs/creacion-de-tickets/spec.md` (reloj fijo 2026-12-01T12:00:00Z), con `@F-02`, `@O-01`,
  `@CP-NN` y la etiqueta del change; verificar que fallan.
- [x] 1.3 Definir `iniciar_sesion` en `tests/seguridad/conftest.py` (POST `/api/sesion`) y agregar a
  `matriz-permisos.yaml`: CP-01 sin sesión crea ticket → 401; CP-02 Pedro crea ticket → 403; CP-03
  María crea ticket → 201; CP-04 sin sesión lee categorías → 401; CP-05 sin sesión lista usuarios de
  ejemplo → 200; verificar que la matriz corre y falla por falta de rutas.

## 2. Decisiones (skill decisions-record)

- [x] 2.1 Escribir ADR-006 (sesión simulada con cookie), ADR-007 (modelo de datos) y ADR-009
  (correlación `X-Request-Id`/`usuario.id` y caché de catálogos; ADR-008 ya está registrado) con
  `docs/decisions/adr-template.md`, agregarlos al índice de `docs/DECISIONS.md` y enlazar ADR-007 desde
  «Modelo de datos y por qué»; JP los acepta antes de 3.1.
- [ ] 2.2 Avisar el choque de ADR-008 con la regla de idioma de `.rulesync/rules/10-starter.md` para
  corregirla en `mvp-starter-python` (no se edita desde el producto); verificar que el aviso quedó en
  la descripción del PR.

## 3. Dominio (skill dev-backend-python)

- [x] 3.1 `identidad/dominio/`: `Perfil`, `Usuario` (frozen) y el puerto `RepositorioDeUsuarios`;
  pruebas unitarias en verde con `make test`.
- [x] 3.2 `tickets/dominio/`: `Estado`, `Accion`, `TipoItil`, `Categoria`, `Ticket`, `EventoTicket`, el
  puerto `RepositorioDeTickets` (incluye `obtener_categoria` y `listar_categorias`), `crear_ticket(...)`
  (recorta espacios; título 1–120, descripción 1–4.000, categoría existente) y `puede_crear(perfil)`,
  con los nombres de ADR-008; pruebas unitarias de cada regla en verde.

## 4. Repositorio y migración (skill dev-backend-python)

- [x] 4.1 `api/migrations/0001_usuarios_tickets_eventos.sql` con las cuatro tablas `STRICT`, sus
  restricciones con nombre, los triggers, los índices, los seis usuarios de ejemplo y las siete
  categorías (design · decisión 2); verificar que `make up` la aplica sin error y que `strftime` acepta
  el sufijo `Z` (si no, anotar el ajuste en el design).
- [x] 4.2 Repositorio D1 de usuarios (`obtener`, `listar`) y de tickets (`listar_categorias`,
  `obtener_categoria`, `crear` con ticket y evento en un `batch()`); pruebas contra `pywrangler dev`
  que confirman que el evento apunta al ticket creado (si `last_insert_rowid()` falla, plan B del
  design), que un título de 121 caracteres y un `UPDATE` de un evento se rechazan en la base.

## 5. Servicio (skill dev-backend-python)

- [x] 5.1 `identidad/servicio.py` (listar usuarios, entrar, usuario actual) y `tickets/servicio.py`
  (`crear` con el reloj inyectado y el perfil); pruebas con repositorios falsos en verde.

## 6. Rutas (skill dev-backend-python)

- [x] 6.1 `identidad/rutas.py`: `GET /api/usuarios-de-ejemplo`, `POST`/`GET`/`DELETE /api/sesion` con
  la cookie de ADR-006, y `UsuarioActualDep` publicado en `identidad/__init__.py` (asignando
  `request.state.usuario_id`, ADR-009); pruebas con `TestClient`.
- [x] 6.2 `plataforma/`: middleware de `X-Request-Id`, agregar `"request.id"` a `CAMPOS_PERMITIDOS` en
  `plataforma/registro.py` y emitir `request__id` y `usuario__id` en `_contexto()` de
  `plataforma/errores.py` (ADR-009); pruebas unitarias y con `TestClient`.
- [x] 6.3 `tickets/rutas.py`: `GET /api/categorias` y `POST /api/tickets` (201; 401 sin sesión; 403
  agente; 422 RFC 9457 con el campo inválido); registrar ambos routers en `principal/`; pruebas con
  `TestClient`.
- [x] 6.4 `make openapi` y commitear `docs/openapi.json`; `make lint` (import-linter incluido) y la
  matriz de permisos CP-01 a CP-05 en verde.

## 7. Front (skill dev-frontend-react)

- [x] 7.1 Cliente único `web/src/plataforma/api.ts` con errores RFC 9457 tipados; `tsc` en verde.
- [x] 7.2 Feature `acceso`: «Entrar como» (lista por perfil, `staleTime` de 5 min en `usuarios-de-ejemplo`,
  ADR-009), barra superior con usuario actual y «Cambiar de usuario», vista de agente; override en
  `web/.oxlintrc.json`; escenarios de `acceso-simulado.feature` en verde.
- [x] 7.3 Feature `tickets`: «Crear ticket» con categorías (`staleTime` de 5 min en `categorias`, ADR-009),
  plantilla precargada (sin pisar lo escrito), límites de largo, errores por campo y confirmación con
  número, estado Abierto y tipo ITIL; escenarios de `creacion-de-tickets.feature` en verde.

## 8. Cierre

- [x] 8.1 `make format`, `make lint`, `make test` y `make acceptance MARCAS="change-mvp01-ola1-entrar-y-crear-ticket or acceso-simulado or creacion-de-tickets"` en verde; anotar el resultado en el PR.

## Workflow follow-up

- Abrir el PR con la skill `open-pr`; el merge lo hace JP.
- Archivar el change antes que los de las olas siguientes: las olas 3 a 6 modifican capacidades que nacen en olas anteriores.
