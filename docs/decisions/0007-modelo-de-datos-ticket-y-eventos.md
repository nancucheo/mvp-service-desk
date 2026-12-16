---
status: Aceptada
date: 2026-12-16
decision-makers: JP
---

# ADR-007 · El modelo de datos son cuatro tablas `STRICT` con restricciones: `usuario`, `categoria`, `ticket` y `evento_ticket`

Área: Modelo de datos · Autor: JP (asistido por Claude Code:claude-opus-5-5) · Origen: diseño de `mvp01-ola1-entrar-y-crear-ticket` · decisiones 2, 3 y 9 · Registrada: 2026-12-16 19:55 (Chile) · Relacionadas: ADR-003, ADR-004, ADR-005, ADR-008, ADR-ST-007, ADR-ST-012, ADR-ST-013, ADR-ST-014

## Contexto y problema

Las seis olas guardan usuarios de ejemplo, el catálogo de categorías, el ticket con su estado y
responsable, y un evento inmutable por acción (ADR-003, ADR-004). La cola y los conteos leen el estado
actual en cada request, y la demora sale de los eventos (ADR-005). D1 es SQLite: `VARCHAR(n)` no limita
el largo, Cloudflare recomienda tablas `STRICT` y D1 hace cumplir las claves foráneas por defecto
(documentación de D1, vía Context7). JP pidió que cada campo tenga un tipo y límites acordes a lo que
guarda.

## Opciones consideradas

| Opción | Por qué se descartó |
|---|---|
| Todo `TEXT` sin restricciones (primera propuesta de la IA) | JP la objetó: no expresaba qué guarda cada campo |
| `VARCHAR(n)` para los largos | SQLite no lo hace cumplir y las tablas `STRICT` no lo admiten |
| Estado actual calculado solo desde los eventos (event sourcing puro) | La cola y los conteos leen el estado en cada request y, con el límite de CPU del Worker (ADR-ST-007), conviene una columna indexada. La demora sigue saliendo de los eventos |
| Catálogo de categorías como constante en el código, con `tipo_itil` copiado en el ticket | Duplica el catálogo entre el código y la base, y sumar áreas de soporte (S-03) exigiría cambiar código |
| `tickets` hace JOIN directo con `usuario` | Acopla `tickets` a una tabla de otro módulo, algo que import-linter no ve (ADR-ST-012) |

## Resultado de la decisión

Cuatro tablas `STRICT`, con nombres según ADR-008, y el significado de cada campo en restricciones con
nombre. El DDL completo está en el `design.md` del change de la ola 1 y se aplica en
`api/migrations/0001_usuarios_tickets_eventos.sql`.

| Tabla | Dueño | Campos y reglas principales |
|---|---|---|
| `usuario` | `identidad` | `id` (slug `[a-z0-9_]`, 2–32), `nombre` (1–80), `perfil` (`solicitante` \| `agente`) |
| `categoria` | `tickets` | `id` (slug, 2–40), `nombre` (único, 1–60), `tipo_itil` (`incidente` \| `solicitud_de_servicio`), `plantilla` (1–500), `orden` (único, ≥ 1) |
| `ticket` | `tickets` | `id` entero autoincremental; `titulo` (1–120); `descripcion` (1–4.000); `categoria_id` → `categoria`; `estado` (los cinco de ADR-003); `solicitante_id` → `usuario`; `responsable_id` → `usuario`, admite `NULL`; `creado_en`, `actualizado_en`; `version` (≥ 1) |
| `evento_ticket` | `tickets` | `id` entero autoincremental (da el orden); `ticket_id`; `actor_id`; `accion` (las ocho de ADR-003); `estado_anterior` (`NULL` solo en Crear); `estado_nuevo`; `responsable_anterior_id`, `responsable_nuevo_id`; `nota` (1–1.000, obligatoria justo en Resolver, Rechazar y Cancelar); `ocurrido_en` |

- **Largos medidos sin los espacios de los extremos**, con `CHECK (length(trim(x)) BETWEEN …)`.
- **Fechas** en `TEXT` ISO 8601 UTC con un solo formato, `2026-12-01T12:00:00.000Z`, comprobado con
  `strftime` (ADR-ST-014). Así el orden alfabético coincide con el cronológico y la demora se calcula
  con `julianday()`.
- **Responsable obligatorio** en En progreso y Esperando confirmación (`ck_ticket__responsable`,
  ADR-003).
- **Eventos inmutables:** triggers `tr_evento_ticket__sin_update` y `tr_evento_ticket__sin_delete`
  (ADR-004).
- **Tipo ITIL** se lee de la categoría; no se copia en el ticket.
- **`version`** sirve para el control de concurrencia de Tomar y Reasignar (olas 3 y 5).
- **Datos sembrados** en la migración: los seis usuarios de ejemplo y las siete categorías.
- **Índices:** `ix_ticket__estado_creado_en` (cola y conteos), `ix_ticket__solicitante_id_creado_en`
  («Mis tickets»), `ix_evento_ticket__ticket_id_id` (historial), `ix_evento_ticket__accion_ocurrido_en`
  (demora).
- **Límite entre módulos:** las claves foráneas hacia `usuario` se mantienen, pero el repositorio de
  `tickets` no consulta `usuario`. Los nombres los pide a `identidad` por su API pública, con una sola
  consulta `IN` por respuesta.

### Consecuencias

- ✅ La base rechaza datos sin sentido aunque se salte la API: largos, estados, acciones, fechas mal
  formadas, tickets en curso sin responsable y cambios a eventos.
- ✅ Sumar áreas de soporte se reduce a agregar `area_id` a `categoria` (y a `ticket` si hace falta).
- ✅ El modelo base sirve a las seis olas sin otra migración.
- ⚠️ Las reglas viven en dos lugares (dominio y base): una prueba de repositorio confirma que la base
  rechaza lo mismo que el dominio.
- ⚠️ Falta verificar en `pywrangler dev` que `strftime` de D1 acepte el sufijo `Z` y que la migración
  admita triggers. Si algo falla, esa regla queda solo en el dominio y se anota aquí.
- ⚠️ El catálogo de categorías no se administra desde la aplicación en la v1: cambiarlo exige una
  migración.

### Reglas para agentes (confirmación)

- Toda tabla nueva es `STRICT`, con tipos `TEXT`, `INTEGER`, `REAL` o `BLOB`, y sus límites como `CHECK`
  con nombre (ADR-008); no uses `VARCHAR(n)`.
- No agregues prioridad, urgencia ni impacto (ADR-001), ni columnas que dupliquen datos de la categoría
  en el ticket.
- Toda acción actualiza `ticket` e inserta su `evento_ticket` en un solo `batch()` (ADR-004).
- No escribas `UPDATE` ni `DELETE` sobre `evento_ticket`.
- La demora se calcula desde `evento_ticket`, no desde columnas del ticket (ADR-005).
- El repositorio de `tickets` no consulta la tabla `usuario`; usa la API pública de `identidad`.
- Un cambio del esquema va en una migración nueva en `api/migrations/`; nunca edites una ya aplicada.
