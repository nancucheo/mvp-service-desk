---
status: Completada
date: 2026-12-16
---

# INV-005 · ¿Hay un estándar para manejar nulos, campos ausentes y strings vacíos en una API JSON?

Autor: JP (asistido por Claude Code:claude-opus-5-5) · Pedida por: diseño de `mvp01-ola1-entrar-y-crear-ticket` (decisión 8), al definir cómo la API trata `null`, campos ausentes y textos vacíos

## Pregunta

¿Qué dicen los estándares y las guías de diseño de APIs sobre `null`, un campo ausente y un string vacío,
para fijar una sola regla en la API del Service Desk (entrada, salida y base de datos)?

## Punto de partida

La propuesta de la IA en el diseño de la ola 1: `null` significa «no hay o no aplica» y un texto vacío
nunca es válido; un obligatorio ausente, en `null` o vacío da 422; la respuesta siempre incluye la clave,
con `null` si no hay valor; no hay textos opcionales ni `PATCH`. JP pidió contrastarla con un estándar
antes de registrarla.

## Fuentes

| # | Fuente | Tipo (oficial, estudio, artículo, prueba propia) | Fecha |
|---|---|---|---|
| 1 | [RFC 7396: JSON Merge Patch](https://www.rfc-editor.org/rfc/rfc7396) | Oficial (IETF, Proposed Standard) | 2014-10 |
| 2 | [Zalando RESTful API and Event Guidelines](https://opensource.zalando.com/restful-api-guidelines/) · [repo](https://github.com/zalando/restful-api-guidelines) | Guía de la industria | Consultada 2026-12-16 |
| 3 | [JSON Guidelines (mirror de idealo de las guías de Zalando)](https://idealo.github.io/postman-restful-api-guidelines/json-guidelines/JsonGuidelines.html) | Guía de la industria (copia) | Consultada 2026-12-16 |
| 4 | [HMCTS RESTful API Standards](https://hmcts.github.io/restful-api-standards) · [Hypatos Guidelines](https://hypatos.github.io/restful-api-guidelines) · [Hackney API Playbook](https://playbook.hackney.gov.uk/api-playbook/Development%20Lifecycle/Designing%20your%20API/data-formats) | Guías derivadas de Zalando | Consultadas 2026-12-16 |
| 5 | [Google JSON Style Guide](https://google.github.io/styleguide/jsoncstyleguide.html) | Guía de la industria | Consultada 2026-12-16 |
| 6 | [Google AIP-203: Field behavior](https://google.aip.dev/203) | Guía de la industria | Consultada 2026-12-16 |
| 7 | [Google AIP-149: Unset field values](https://google.aip.dev/149) | Guía de la industria | Consultada 2026-12-16 |
| 8 | [Pydantic 2.14.1 · StringConstraints](https://github.com/pydantic/pydantic/blob/v2.14.1/docs/api/standard_library_types.md) (vía Context7) | Oficial | Consultada 2026-12-16 |

## Hallazgos

1. No hay un estándar formal (IETF/ISO) sobre nulos frente a vacíos en APIs. Hay normas que fijan
   piezas sueltas y guías de la industria.
2. En JSON Merge Patch, un miembro en `null` borra el valor y un miembro ausente lo deja igual. Es el
   único estándar donde `null` y ausente significan distinto (1).
3. Zalando exige (MUST) que `null` y una propiedad ausente tengan la misma semántica (2). Lo repiten guías
   derivadas, como HMCTS (4).
4. Zalando pide no usar `null` en booleanos y representar un arreglo vacío como `[]`, no como `null`
   (2, 3). La fuerza de la regla cambia según la copia: en idealo, booleano es MUST y arreglo es SHOULD
   (3); en Hackney, ambas son MUST (4).
5. Google JSON Style Guide recomienda, de forma suave, considerar omitir las propiedades vacías o en
   `null` (5).
6. En un campo obligatorio, un valor «falso» como el string vacío no se distingue de uno no enviado y es
   un error (6). Distinguir «no enviado» de «enviado vacío» solo se justifica cuando importa (7).
7. Pydantic `StringConstraints` tiene `strip_whitespace`, `min_length` y `max_length`;
   `strip_whitespace` no se puede pasar por `Field()` (8).

**No verificado:**

- La fuerza exacta (MUST o SHOULD) de las reglas de booleanos y arreglos en la página oficial de Zalando:
  el texto extraído salió ilegible.
- El texto completo de AIP-149 y de la página oficial de Zalando: solo se leyeron extractos.
- Qué dicen las guías de Azure sobre `null` y ausente: la búsqueda no encontró esa sección.
- Si Pydantic 2.14.4 recorta los espacios antes de medir el largo: la documentación consultada no lo
  dice. Se prueba al aplicar.
- Que OpenAPI 3.1 separe `required` de nulable (`type: [string, "null"]`): viene de conocimiento previo,
  no de esta búsqueda.

## Decisiones que informa

| Pregunta de diseño | Resuelta en |
|---|---|
| ¿Cómo trata la API `null`, campos ausentes y strings vacíos en la entrada, la salida y la base? | ADR-008 |
