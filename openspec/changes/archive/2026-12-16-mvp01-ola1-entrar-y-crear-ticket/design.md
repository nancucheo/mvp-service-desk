# Design

## Context

El repo es el esqueleto del starter: `api/src/modulos/` solo tiene `ejemplo`, no hay migraciones de D1,
el front es una pantalla de salud y la matriz de permisos está vacía (`casos: []`), con el fixture
`iniciar_sesion` sin definir. Esta ola crea lo que usan las seis: la sesión simulada, las tablas del
ticket y de su historial, y el primer caso de uso (Crear). Motivación y alcance: ver `proposal.md`.

Versiones del lockfile: FastAPI 0.168.1, Pydantic 2.14.4, React 19.3, TanStack Query 5.108, Vite 8.4.
Las APIs puntuales (cookies en FastAPI, `batch()` de D1, `useMutation`) se verifican con Context7 al
aplicar, como pide `dev-backend-python` y `dev-frontend-react`.

## Goals / Non-Goals

**Goals:**

- Dos módulos con las cuatro capas de ADR-ST-012: `identidad` (usuarios de ejemplo y sesión) y
  `tickets` (catálogo, ticket, evento, Crear).
- Un esquema de D1 que ya soporte las acciones y las métricas de las olas 2 a 6 sin otra migración del
  modelo base (ADR-007).
- Crear el ticket y su evento en una sola escritura atómica (ADR-004).
- El fixture `iniciar_sesion` de la matriz de permisos y sus primeras filas.

**Non-Goals:**

- Cola, detalle, historial visible, «Mis tickets» y las demás acciones: olas 2 a 6.
- Login real, contraseñas, tokens firmados o un tercer perfil (ADR-002).
- Administrar el catálogo de categorías: se siembra en la migración y no se edita en la v1.
- Generador de tipos TypeScript desde `docs/openapi.json`: se escriben a mano los tres tipos que usa
  esta ola, y la herramienta queda [Pendiente] (ver Open Questions).

## Decisions

### 1. Sesión simulada con una cookie que guarda el id del usuario (ADR-006, Aceptada)

`POST /api/sesion` con `{usuario_id}` valida que el usuario exista y responde con una cookie
`sd_usuario=<id>`, `HttpOnly`, `SameSite=Strict`, `Path=/api`. `GET /api/sesion` devuelve el usuario
actual (401 si no hay cookie o el id no existe) y `DELETE /api/sesion` borra la cookie. Las rutas de
tickets dependen de `UsuarioActualDep`, que resuelve la cookie contra la tabla `usuario`.

- **Alternativa: encabezado `X-Usuario` guardado en `localStorage`.** Descartada: `dev-frontend-react`
  prohíbe guardar la identidad en el storage y cada request tendría que agregarlo a mano.
- **Alternativa: cookie firmada o JWT.** Descartada: ADR-002 acepta que cualquiera entre como cualquiera;
  firmar no protege nada y suma un secreto.

Vale para las seis olas: registrada como **ADR-006** en `docs/decisions/0006-sesion-simulada-con-cookie.md`.

### 2. Modelo de datos en tablas `STRICT` con restricciones (ADR-007, Aceptada)

D1 es SQLite: `VARCHAR(n)` se acepta pero no limita el largo, y Cloudflare recomienda tablas `STRICT`
(documentación de D1 vía Context7). D1 hace cumplir las claves foráneas por defecto. Por eso los tipos
son `TEXT`/`INTEGER` y el significado de cada campo va en restricciones con nombre: largos, valores
permitidos, formato de fecha y reglas entre columnas. El dominio valida primero, para dar un 422 claro
por campo; las restricciones son la segunda barrera. Los nombres siguen la convención de la decisión 8.

```sql
CREATE TABLE usuario (
  id      TEXT PRIMARY KEY,
  nombre  TEXT NOT NULL,
  perfil  TEXT NOT NULL,
  CONSTRAINT ck_usuario__id     CHECK (length(id) BETWEEN 2 AND 32 AND id NOT GLOB '*[^a-z0-9_]*'),
  CONSTRAINT ck_usuario__nombre CHECK (length(trim(nombre)) BETWEEN 1 AND 80),
  CONSTRAINT ck_usuario__perfil CHECK (perfil IN ('solicitante', 'agente'))
) STRICT;

CREATE TABLE categoria (
  id         TEXT PRIMARY KEY,
  nombre     TEXT NOT NULL UNIQUE,
  tipo_itil  TEXT NOT NULL,
  plantilla  TEXT NOT NULL,
  orden      INTEGER NOT NULL UNIQUE,
  CONSTRAINT ck_categoria__id        CHECK (length(id) BETWEEN 2 AND 40 AND id NOT GLOB '*[^a-z0-9_]*'),
  CONSTRAINT ck_categoria__nombre    CHECK (length(trim(nombre)) BETWEEN 1 AND 60),
  CONSTRAINT ck_categoria__tipo_itil CHECK (tipo_itil IN ('incidente', 'solicitud_de_servicio')),
  CONSTRAINT ck_categoria__plantilla CHECK (length(trim(plantilla)) BETWEEN 1 AND 500),
  CONSTRAINT ck_categoria__orden     CHECK (orden >= 1)
) STRICT;

CREATE TABLE ticket (
  id              INTEGER PRIMARY KEY AUTOINCREMENT,
  titulo          TEXT NOT NULL,
  descripcion     TEXT NOT NULL,
  categoria_id    TEXT NOT NULL REFERENCES categoria (id),
  estado          TEXT NOT NULL,
  solicitante_id  TEXT NOT NULL REFERENCES usuario (id),
  responsable_id  TEXT REFERENCES usuario (id),
  creado_en       TEXT NOT NULL,
  actualizado_en  TEXT NOT NULL,
  version         INTEGER NOT NULL DEFAULT 1,
  CONSTRAINT ck_ticket__titulo         CHECK (length(trim(titulo)) BETWEEN 1 AND 120),
  CONSTRAINT ck_ticket__descripcion    CHECK (length(trim(descripcion)) BETWEEN 1 AND 4000),
  CONSTRAINT ck_ticket__estado         CHECK (estado IN
    ('abierto', 'en_progreso', 'esperando_confirmacion', 'cerrado', 'cancelado')),
  CONSTRAINT ck_ticket__creado_en      CHECK (creado_en = strftime('%Y-%m-%dT%H:%M:%fZ', creado_en)),
  CONSTRAINT ck_ticket__actualizado_en CHECK (actualizado_en = strftime('%Y-%m-%dT%H:%M:%fZ', actualizado_en)
                                              AND actualizado_en >= creado_en),
  CONSTRAINT ck_ticket__version        CHECK (version >= 1),
  CONSTRAINT ck_ticket__responsable    CHECK (estado NOT IN ('en_progreso', 'esperando_confirmacion')
                                              OR responsable_id IS NOT NULL)
) STRICT;

CREATE TABLE evento_ticket (
  id                       INTEGER PRIMARY KEY AUTOINCREMENT,
  ticket_id                INTEGER NOT NULL REFERENCES ticket (id),
  actor_id                 TEXT NOT NULL REFERENCES usuario (id),
  accion                   TEXT NOT NULL,
  estado_anterior          TEXT,
  estado_nuevo             TEXT NOT NULL,
  responsable_anterior_id  TEXT REFERENCES usuario (id),
  responsable_nuevo_id     TEXT REFERENCES usuario (id),
  nota                     TEXT,
  ocurrido_en              TEXT NOT NULL,
  CONSTRAINT ck_evento_ticket__accion CHECK (accion IN
    ('crear', 'tomar', 'soltar', 'reasignar', 'resolver', 'confirmar', 'rechazar', 'cancelar')),
  CONSTRAINT ck_evento_ticket__estado_anterior CHECK (estado_anterior IN
    ('abierto', 'en_progreso', 'esperando_confirmacion', 'cerrado', 'cancelado')),
  CONSTRAINT ck_evento_ticket__estado_nuevo CHECK (estado_nuevo IN
    ('abierto', 'en_progreso', 'esperando_confirmacion', 'cerrado', 'cancelado')),
  CONSTRAINT ck_evento_ticket__nota        CHECK (nota IS NULL OR length(trim(nota)) BETWEEN 1 AND 1000),
  CONSTRAINT ck_evento_ticket__ocurrido_en CHECK (ocurrido_en = strftime('%Y-%m-%dT%H:%M:%fZ', ocurrido_en)),
  CONSTRAINT ck_evento_ticket__crear       CHECK ((accion = 'crear') = (estado_anterior IS NULL)),
  CONSTRAINT ck_evento_ticket__nota_exigida CHECK ((accion IN ('resolver', 'rechazar', 'cancelar'))
                                                   = (nota IS NOT NULL))
) STRICT;

CREATE TRIGGER tr_evento_ticket__sin_update BEFORE UPDATE ON evento_ticket
  BEGIN SELECT RAISE(ABORT, 'evento inmutable'); END;
CREATE TRIGGER tr_evento_ticket__sin_delete BEFORE DELETE ON evento_ticket
  BEGIN SELECT RAISE(ABORT, 'evento inmutable'); END;

CREATE INDEX ix_ticket__estado_creado_en           ON ticket (estado, creado_en);
CREATE INDEX ix_ticket__solicitante_id_creado_en   ON ticket (solicitante_id, creado_en);
CREATE INDEX ix_evento_ticket__ticket_id_id        ON evento_ticket (ticket_id, id);
CREATE INDEX ix_evento_ticket__accion_ocurrido_en  ON evento_ticket (accion, ocurrido_en);
```

- **Fechas:** `TEXT` ISO 8601 UTC (ADR-ST-014) en un solo formato, `2026-12-01T12:00:00.000Z`, que
  `strftime` comprueba. Con un formato único, el orden alfabético coincide con el cronológico (cola,
  historial) y la demora se calcula con `julianday()` (ola 6, ADR-005).
- **Responsable obligatorio** en En progreso y Esperando confirmación (ADR-003, D-15): lo valida el
  dominio y lo refuerza `ck_ticket__responsable`. El check mira solo cómo queda la fila del ticket, así
  que no complica los dos eventos de Resolver por otro agente.
- **Eventos inmutables** (ADR-004): no hay rutas ni métodos para modificarlos, y además dos triggers
  abortan cualquier `UPDATE` o `DELETE`.
- **Nota o motivo:** obligatorio justo en Resolver, Rechazar y Cancelar (tabla de acciones de ADR-003).
- **El tipo ITIL se lee de la categoría** y no se copia en el ticket: el catálogo no se edita en la v1.
- **`version`** se agrega ya para el control de concurrencia de Tomar y Reasignar (olas 3 y 5).
- **Datos sembrados** en la migración `0001`: los seis usuarios de ejemplo (`maria`, `jorge`, `camila`,
  `pedro`, `ana`, `patricia`) y las siete categorías, porque son datos del producto, no de prueba.
- **Alternativa: estado actual calculado solo desde los eventos (event sourcing puro).** Descartada: la
  cola y los conteos leen el estado en cada request y, con el límite de CPU del Worker (ADR-ST-007),
  conviene una columna indexada. La demora sigue saliendo de los eventos (ADR-005).
- **Alternativa: `VARCHAR(n)` para los largos.** Descartada: SQLite no lo hace cumplir y las tablas
  `STRICT` no lo admiten.
- **A verificar al aplicar** (`pywrangler dev`): que `strftime` de D1 acepte el sufijo `Z` y que la
  migración admita triggers. Si algo falla, esa regla queda solo en el dominio y se anota aquí.

Registrada, junto con las decisiones 3 y 9, como **ADR-007** en
`docs/decisions/0007-modelo-de-datos-ticket-y-eventos.md`.

### 3. El catálogo de categorías es una tabla de D1

Las siete categorías viven en la tabla `categoria`, sembrada en la migración y expuesta por
`GET /api/categorias` en su `orden`. El servicio de `tickets` busca la categoría por `categoria_id` antes
de crear el ticket: si no existe, responde 422. La clave foránea es la segunda barrera.

- **Alternativa: constante en el dominio.** Descartada: duplica el catálogo entre el código y las
  restricciones de la base, y sumar áreas de soporte (S-03) exigiría cambiar código. Con la tabla, ese
  escenario se reduce a agregar `area_id` a `categoria`.

### 4. Crear es una escritura atómica con `batch()`

El servicio arma el ticket y su evento Crear con la hora de `RelojDep` y el repositorio los inserta en
un solo `batch()`: `INSERT INTO ticket … RETURNING id` no se puede encadenar dentro del batch, así que el
evento usa `last_insert_rowid()` en su `INSERT … SELECT`. Si el batch falla, no queda ni ticket ni
evento (ADR-004).

- **Alternativa: id generado en la app (UUID).** Más simple para encadenar, pero el número del ticket
  deja de ser corto y legible para el solicitante. Se usa como plan B si `last_insert_rowid()` no se
  comporta como se espera dentro de `batch()` (ver Risks).

### 5. Los permisos de perfil viven en el dominio de `tickets`, sin importar `identidad`

`tickets/dominio/permisos.py` define `puede_crear(perfil: str) -> bool`. El dominio no importa
`modulos.identidad`, porque su `__init__.py` trae FastAPI y el contrato «el dominio es Python puro» de
import-linter revisa también las importaciones indirectas. La ruta pasa el perfil del usuario actual al
servicio. Es el «un solo lugar del dominio» de ADR-003, que las olas 3 a 6 extienden con la tabla de
transiciones.

### 6. `UsuarioActualDep` lo publica `identidad`, no `plataforma`

`dev-backend-python` pone la sesión en `plataforma/dependencias.py`, pero resolverla exige leer la tabla
`usuario`, y `plataforma` no puede importar módulos (ADR-ST-012). Por eso `identidad/__init__.py`
publica `UsuarioActualDep` y `tickets/rutas.py` la importa por esa API pública.

### 7. Front: dos features y navegación por estado, sin router

- `web/src/features/acceso/`: pantalla «Entrar como», barra superior con el usuario actual y «Cambiar de
  usuario», y la vista de agente (por ahora, un aviso de que la cola llega en la próxima ola).
- `web/src/features/tickets/`: formulario «Crear ticket» y la confirmación con número, estado y tipo
  ITIL.
- `App.tsx` decide qué mostrar según `useSesion()` (TanStack Query, clave `['acceso','sesion']`). No se
  agrega `react-router`: con dos pantallas por perfil no se justifica una dependencia; se reevalúa en la
  ola 2, cuando aparezcan el detalle y la cola.
- Plantilla: al cambiar la categoría, la descripción se reemplaza por la nueva plantilla solo si está
  vacía o es igual a la plantilla anterior; así no se pierde lo que la persona escribió.
- Cliente único `web/src/plataforma/api.ts` con errores RFC 9457 tipados (`dev-frontend-react` §3).
- Estilo: no existe `docs/DESIGN-SYSTEM.md`; se usan los valores de Carbon del README del prototipo
  (etiqueta de estado Abierto `#e0e0e0`/`#161616`, acción `#0f62fe`), y se avisa que falta el
  documento.

### 8. Nomenclatura en español y nulos y vacíos, iguales en todas las capas (ADR-008, Aceptada)

JP decidió identificadores en español, sin tildes ni ñ, y una convención única para la base, el
dominio, la API y el front: el mismo nombre de punta a punta (columna `creado_en` = atributo del dominio
= campo del JSON = campo del tipo TypeScript), sin pasar a `camelCase` en ninguna capa.

| Elemento | Regla | Ejemplo |
|---|---|---|
| Tablas | Sustantivo singular, `snake_case`, ASCII | `usuario`, `evento_ticket` |
| Clave primaria | Siempre `id` | `categoria.id` |
| Clave foránea | `<tabla>_id`, o `<rol>_id` si hay más de una a la misma tabla | `ticket_id`, `responsable_id` |
| Antes y después | `<campo>_anterior` / `<campo>_nuevo`, con `_id` al final si es FK | `responsable_nuevo_id` |
| Fechas y horas | Participio + `_en`, UTC ISO 8601 | `creado_en`, `ocurrido_en` |
| Booleanos | `es_` / `tiene_` | `es_activa` |
| Duraciones y cantidades | Con la unidad | `demora_segundos` |
| Valores de enumeración | Código `snake_case`; la etiqueta sale del glosario | `esperando_confirmacion` |
| Restricciones, índices, triggers | `ck_`, `ix_`, `tr_` + tabla + `__` + columnas o regla | `ck_ticket__responsable` |

- **Alternativa: identificadores en inglés**, como dice `.rulesync/rules/10-starter.md`. Descartada por
  JP: el código del starter y la skill `dev-backend-python` ya están en español, y así el código usa el
  mismo lenguaje que el glosario y las specs.
- **Choque con el starter:** la regla de `10-starter.md` no se edita desde el producto (ADR-ST-017). Se
  avisa para corregirla en `mvp-starter-python`.

Nulos y vacíos, contrastado con estándares y guías en [INV-005](../../../docs/research/INV-005-nulos-y-vacios-en-apis.md):
`null` y ausente significan lo mismo; un obligatorio ausente, en `null`, vacío o con solo espacios da
422; los textos se recortan antes de validar y guardar; la respuesta siempre trae la clave (`null` si no
hay valor), las listas van como `[]` y nunca hay `""`. En esta ola: modelos de entrada con
`StringConstraints(strip_whitespace=True, min_length=1, max_length=N)` y `extra="forbid"`, y el dominio
recorta y valida de nuevo.

Registrada como **ADR-008** en
`docs/decisions/0008-nomenclatura-en-espanol-y-nulos-en-todas-las-capas.md`.

### 9. `tickets` no consulta la tabla `usuario`

Las claves foráneas `ticket.solicitante_id`, `ticket.responsable_id` y las de `evento_ticket` apuntan a
`usuario`, que es de `identidad`: dan integridad en la base. Pero el repositorio de `tickets` no
consulta ni hace JOIN con `usuario`. Cuando necesita nombres (el `solicitante` y el `responsable` de la
respuesta), se los pide a `identidad` por su API pública, con una sola consulta `IN` por respuesta,
nunca una por fila. Así, si `identidad` cambia (login real, otro servicio), `tickets` no cambia.

- **Alternativa: JOIN directo con `usuario` desde `tickets`.** Más simple y una consulta menos, pero
  acopla `tickets` a una tabla de otro módulo, algo que import-linter no ve (ADR-ST-012).

### 10. Correlación de requests (`X-Request-Id` y `usuario.id`) y caché de catálogos (ADR-009, Aceptada)

Basado en [INV-006](../../../docs/research/INV-006-alta-concurrencia-workers-d1-y-sre.md):

- **`usuario.id` en logs de error:** `UsuarioActualDep` guarda `request.state.usuario_id = usuario.id` al
  autenticar y `_contexto()` en `plataforma/errores.py` lo lee con `getattr(request.state, "usuario_id",
  None)` para pasarlo como `usuario__id` a `registrar()` (ya está en `CAMPOS_PERMITIDOS`, y `plataforma`
  sigue sin importar `identidad`).
- **`request.id` transversal:** un middleware en `plataforma/` propaga `X-Request-Id` entrante si cumple
  formato seguro (ASCII alfanumérico/`-`/`_`, máx. 64 caracteres) o genera un UUID hex, lo guarda en
  `request.state.request_id`, lo devuelve en `X-Request-Id` de cada respuesta y lo pasa como `request__id`
  en `_contexto()`. Se agrega `"request.id"` a `CAMPOS_PERMITIDOS` en `plataforma/registro.py`.
- **Caché de catálogos en el front:** las queries de TanStack Query para `GET /api/usuarios-de-ejemplo` y
  `GET /api/categorias` usan `staleTime: 5 * 60 * 1000` (5 min), evitando viajes repetidos al hilo único
  de D1 por datos sembrados que no cambian en la v1.

Registrada como **ADR-009** en
`docs/decisions/0009-correlacion-de-requests-y-cache-de-catalogos.md`.

## Contrato de la API (ola 1)

Planificado, no generado: `docs/openapi.json` sale del código con `make openapi` y al aplicar tiene que
coincidir con esto. Errores en `application/problem+json` (ADR-ST-010); los 422 traen `errores` por campo.

| Método y ruta | Sesión | Entrada | Respuesta |
|---|---|---|---|
| `GET /api/usuarios-de-ejemplo` | No | — | 200 `[UsuarioDeEjemplo]` (CP-05) |
| `POST /api/sesion` | No | `EntrarComo {usuario_id}` | 200 `UsuarioDeEjemplo` + `Set-Cookie: sd_usuario`; 404 usuario inexistente; 422 |
| `GET /api/sesion` | Sí | — | 200 `UsuarioDeEjemplo`; 401 |
| `DELETE /api/sesion` | No | — | 204, borra la cookie |
| `GET /api/categorias` | Sí | — | 200 `[Categoria]` en su orden; 401 (CP-04) |
| `POST /api/tickets` | Sí | `TicketNuevo {titulo 1–120, descripcion 1–4000, categoria_id}` | 201 `Ticket` + `Location: /api/tickets/{id}`; 401 (CP-01); 403 agente (CP-02); 422 |

| Esquema | Campos |
|---|---|
| `UsuarioDeEjemplo` | `id`, `nombre`, `perfil` (`solicitante` \| `agente`) |
| `UsuarioResumen` | `id`, `nombre` |
| `Categoria` | `id`, `nombre`, `tipo_itil` (`incidente` \| `solicitud_de_servicio`), `plantilla` |
| `Ticket` | `id`, `titulo`, `descripcion`, `categoria_id`, `tipo_itil`, `estado`, `solicitante` (`UsuarioResumen`), `responsable` (`UsuarioResumen` \| `null`), `creado_en`, `actualizado_en` |

- `Location` apunta a la ruta de detalle, que nace en la ola 2.
- Formato de fechas en la respuesta: hay que confirmar al aplicar cómo serializa Pydantic 2.14 y dejar
  un solo formato entre la base (con milisegundos) y el JSON.


## Chequeo contra DECISIONS.md

| Decisión | Cómo la respeta este change |
|---|---|
| ADR-001 | El ticket no tiene prioridad, urgencia ni impacto; la categoría la elige la persona |
| Regla de idioma de `10-starter.md` | **Choca:** pide identificadores en inglés y JP decidió español (decisión 8, ADR-008). Se avisa para corregirla en el starter |
| ADR-002 | «Entrar como» sin contraseña; perfiles `solicitante` y `agente`; las vistas dependen solo del perfil; filas de la matriz de permisos para Crear |
| ADR-003 | Estado inicial Abierto sin responsable; Crear solo para solicitante, validado en el dominio de `tickets` |
| ADR-004 | Ticket y evento Crear en un solo `batch()`; sin rutas ni métodos para modificar o borrar eventos, y triggers que lo impiden en la base; hora del reloj inyectado |
| ADR-005 | El evento guarda `ocurrido_en` y `accion`, con índice, para calcular la demora en la ola 6 |
| ADR-ST-010 | Errores con `HTTPException`/422 en RFC 9457; `make openapi` al final |
| ADR-ST-011 | Aceptación en Gherkin antes del código; reloj fijo; matriz de permisos con `iniciar_sesion` definido |
| ADR-006 | Cookie `HttpOnly` resuelta por `UsuarioActualDep` de `identidad` |
| ADR-007 | Migración `0001` con el DDL de la decisión 2 |
| ADR-ST-012 | Módulos `identidad` y `tickets` con capas; `tickets` usa `identidad` solo por su `__init__.py` y no consulta su tabla (decisión 9) |
| ADR-008 | Nombres según la tabla de nomenclatura; nulos y vacíos según la decisión 8 |
| ADR-009 | Middleware `X-Request-Id` y `request.id` en lista blanca; `UsuarioActualDep` guarda `request.state.usuario_id`; `staleTime` de 5 min en catálogos del front |
| ADR-ST-013 | Todo `async def`; repositorios que implementan un puerto; `batch()` para la escritura atómica |
| ADR-ST-014 | `creado_en` y `ocurrido_en` en ISO 8601 UTC con `Z`, en un solo formato comprobado por `strftime` |
| ADR-ST-016 | Sesión, categorías y creación con `useQuery`/`useMutation`; la mutación de sesión invalida `['acceso','sesion']` |

## Risks / Trade-offs

- [`last_insert_rowid()` dentro de `batch()` de D1 no devuelve el id del ticket] → Verificarlo primero
  con una prueba de repositorio en `pywrangler dev`; si falla, usar el plan B de la decisión 4.
- [La cookie sin firma permite entrar como cualquiera con solo cambiar su valor] → Aceptado por ADR-002;
  la cookie es `HttpOnly` y `SameSite=Strict` para no exponerla a scripts ni a otros sitios.
- [La vista de agente queda casi vacía en esta ola] → Es el orden del secuenciador (D-22); la ola 2 trae
  la cola.
- [Tipos TypeScript escritos a mano pueden desalinearse del contrato] → Son tres tipos; se reemplazan
  cuando se elija el generador.
- [Las restricciones de la base y las del dominio pueden desalinearse] → Los largos y los valores
  permitidos se definen una vez en el dominio y una prueba de repositorio intenta guardar un valor
  fuera de rango para confirmar que la base también lo rechaza.

## Migration Plan

Primera migración de D1 (`api/migrations/0001_usuarios_tickets_eventos.sql`), aplicada por `make up` en
local. No hay datos previos ni rollback que cuidar.

## Open Questions

- Herramienta para generar los tipos del front desde `docs/openapi.json`: se decide en la ola 2, que ya
  consume más rutas. No cambia las specs ni las tareas de esta ola.
