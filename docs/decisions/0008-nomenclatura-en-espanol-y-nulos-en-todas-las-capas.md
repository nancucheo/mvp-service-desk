---
status: Aceptada
date: 2026-12-16
decision-makers: JP
---

# ADR-008 · Los identificadores van en español con una sola convención en todas las capas, y la API trata igual `null` y ausente y nunca acepta textos vacíos

Área: Arquitectura · Autor: JP (asistido por Claude Code:claude-opus-5-5) · Origen: diseño de `mvp01-ola1-entrar-y-crear-ticket` · decisión 8 · Registrada: 2026-12-16 19:53 (Chile) · Se basa en: [INV-005](../research/INV-005-nulos-y-vacios-en-apis.md) · Relacionadas: ADR-007, ADR-ST-010, ADR-ST-012, ADR-ST-014

## Contexto y problema

El modelo de datos de la ola 1 usaba nombres armados sobre la marcha, y la API no tenía una regla para
`null`, campos ausentes y textos vacíos. Hace falta una convención única para la base, el dominio, la API
y el front, que sea legible para el negocio y que no cambie al sumar tablas, olas o áreas de soporte.

## Opciones consideradas

| Opción | Por qué se descartó |
|---|---|
| Identificadores en inglés, como dice la regla de idioma de `.rulesync/rules/10-starter.md` | JP eligió español. Razón propuesta por la IA y aceptada por JP: el código del starter (`obtener_reloj`, `BaseDeDatos`) y la skill `dev-backend-python` ya usan español, y así el código habla el mismo lenguaje que el glosario y las specs |
| Omitir en la respuesta las propiedades sin valor (Google JSON Style Guide, INV-005 §5) | Con la clave siempre presente, el contrato OpenAPI declara todo campo `required` y el front tipa `T \| null` en vez de `T?`. Como `null` y ausente significan lo mismo (Zalando, INV-005 §3), un cliente lee igual ambas formas. Propuesta de la IA aceptada por JP |

## Resultado de la decisión

**Nomenclatura.** Identificadores en español, sin tildes ni ñ, en `snake_case` en la base y en el JSON.
El mismo nombre de punta a punta: la columna `creado_en` es el atributo del dominio, el campo del JSON y
el del tipo TypeScript, sin pasar a `camelCase`.

| Elemento | Regla | Ejemplo |
|---|---|---|
| Tablas | Sustantivo singular, `snake_case`, ASCII | `usuario`, `evento_ticket` |
| Clave primaria | Siempre `id` | `categoria.id` |
| Clave foránea | `<tabla>_id`, o `<rol>_id` si hay más de una a la misma tabla | `ticket_id`, `responsable_id` |
| Antes y después | `<campo>_anterior` / `<campo>_nuevo`, con `_id` al final si es FK | `responsable_nuevo_id` |
| Fechas y horas | Participio + `_en`, UTC ISO 8601 (ADR-ST-014) | `creado_en`, `ocurrido_en` |
| Booleanos | `es_` / `tiene_` | `es_activa` |
| Duraciones y cantidades | Con la unidad | `demora_segundos`, `cantidad_abiertas` |
| Valores de enumeración | Código `snake_case`; la etiqueta de la interfaz sale del glosario | `esperando_confirmacion` → «Esperando confirmación» |
| Restricciones, índices, triggers | `ck_`, `ix_`, `tr_` + tabla + `__` + columnas o regla | `ck_ticket__responsable` |

La única excepción es una referencia que la API devuelve como objeto: la columna `solicitante_id` va en
el JSON como `solicitante: {id, nombre}`.

**Nulos y vacíos** (INV-005):

| Dónde | Regla |
|---|---|
| Principio | `null` significa «no hay o no aplica». Un texto vacío nunca es un valor válido. Ninguna capa convierte uno en el otro |
| Entrada | Un obligatorio ausente o en `null` da el mismo 422 (misma semántica, INV-005 §3). Un texto vacío o con solo espacios da 422 (INV-005 §6). Los textos se recortan antes de validar y de guardar, y el largo se mide recortado; los saltos de línea internos se conservan. Los campos que la operación no recibe dan 422 |
| Entrada | No hay textos opcionales: cada acción exige su texto o no lo recibe. No hay `PATCH`; si algún día lo hay, usa la semántica de JSON Merge Patch, RFC 7396 (INV-005 §2) |
| Salida | La clave siempre está presente; si no hay valor, vale `null`. Nunca se devuelve `""`. Las listas van como `[]`, nunca `null`. Los booleanos nunca son `null` (INV-005 §4) |
| Base de datos | Un texto obligatorio es `NOT NULL` con `CHECK (length(trim(x)) >= 1)`. Un texto que admite `NULL` lo usa solo cuando no aplica, con `CHECK (x IS NULL OR length(trim(x)) >= 1)` |
| Front | Envía lo que escribió la persona. El backend recorta, valida y es la fuente de verdad; el front puede ayudar desactivando el envío, pero el mensaje que vale es el 422 por campo |

### Consecuencias

- ✅ Un mismo nombre se busca y se entiende igual en la spec, la base, la API y el front.
- ✅ Sumar tablas o áreas (`area_id`) sigue reglas conocidas de antemano.
- ✅ El cliente nunca distingue entre `""`, `null` y ausente: solo existen «hay valor» y `null`.
- ⚠️ Choca con la regla de idioma de `.rulesync/rules/10-starter.md`, que no se edita desde el producto
  (ADR-ST-017): hay que corregirla en `mvp-starter-python`. Ningún `ADR-ST-NNN` fija el idioma de los
  identificadores.
- ⚠️ Un equipo que no hable español lee peor el código.

### Reglas para agentes (confirmación)

- Escribe tablas, columnas, clases, funciones, campos del JSON y tipos TypeScript en español, sin tildes
  ni ñ, con las reglas de la tabla de nomenclatura.
- No conviertas nombres entre `snake_case` y `camelCase` en ninguna capa.
- Nombra toda restricción, índice y trigger con `ck_`, `ix_` o `tr_` + tabla + `__` + columnas o regla.
- Los modelos de entrada recortan los textos, exigen largo mínimo 1 y rechazan campos extra
  (`extra="forbid"`).
- Ningún modelo de respuesta omite claves: un valor ausente se devuelve como `null`, una lista vacía como
  `[]` y un booleano nunca como `null`.
- No agregues textos opcionales ni rutas `PATCH` sin un ADR que lo decida.
