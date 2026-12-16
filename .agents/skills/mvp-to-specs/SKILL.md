---
name: mvp-to-specs
description: >-
  Convierte un MVP definido con mvp-lean-inception y validado con mvp-prototype
  en specs de OpenSpec: un change por cada ola del MVP, con proposal.md y specs
  de comportamiento (deltas), validado con openspec validate --strict. Úsala
  después de prototipar y antes del diseño técnico. No la uses para escribir
  design.md o tasks.md, elegir tecnología ni programar.
metadata:
  author: JP (asistido por Claude:claude-opus-5-5)
  method: Lean Inception (Paulo Caroli) + OpenSpec
---
# mvp-to-specs

Las specs dicen **qué** debe hacer el producto, en lenguaje del negocio, para que el diseño técnico
y el código se puedan revisar contra ellas. Esta skill las escribe desde el MVP ya definido y
prototipado: no inventa alcance, lo traduce.

**Formato: una sesión corta.** La IA propone, cuestiona y avanza cuando el usuario confirma, igual
que en `mvp-lean-inception` y `mvp-prototype`.

## Reglas

- **Ciclo:** propuesta breve → de 1 a 3 preguntas que cuestionen el valor → guarda el avance en el
  registro de specs → **DETENTE** y espera la respuesta. Lo que el usuario decida manda.
- **Cuestionar para centrar el valor.** Por cada requisito: ¿qué feature y qué hipótesis lo piden? Un
  requisito sin feature del MVP detrás se propone sacar.
- **Solo el MVP.** Solo las olas que el secuenciador marca como MVP. Los incrementos no se
  especifican todavía.
- **Trazabilidad.** Cada requisito lleva su fuente: feature, journey y paso (`F-03 · J-01 · paso 2`),
  y el aprendizaje del prototipo si lo cambió.
- **Usa los términos del glosario** del archivo del MVP.
- **No modifiques** el archivo del MVP ni el prototipo. No crees `design.md` ni `tasks.md`. Además
  de los changes, solo escribe el registro de specs (abajo).
- Si un documento que el usuario indique marca decisiones como ya tomadas y un requisito choca con
  una, anótalo como contradicción y no la resuelvas.
- Escribe en el idioma del MVP, con encabezados y palabras clave de OpenSpec en inglés (abajo).

## Entrada

| Necesita | Dónde | Si falta |
|---|---|---|
| Archivo del MVP | `docs/mvps/MVP<NN>-…/MVP<NN>-…-v<N>.md` | Recomienda `mvp-lean-inception` y no sigas |
| Prototipo de esa versión | `docs/mvps/MVP<NN>-…/prototipo-v<N>/README.md` (mapa y aprendizajes) | Avisa que las specs no estarán validadas con un prototipo y pregunta si seguir |
| OpenSpec inicializado | `openspec/config.yaml` | Pregunta antes: no lo inicialices por tu cuenta |
| Decisiones registradas | Cada fila de «Decisiones para registrar» del archivo del MVP aparece en `docs/DECISIONS.md`, citada como `MVP<NN> v<N> · D-NN`, registrada o anotada como no registrada con su razón | **Detente** y lista las que faltan. Pide registrarlas en `docs/DECISIONS.md` antes de seguir; no las registres tú. Si el MVP no tiene esa sección (versión anterior a esta regla), avisa y pregunta si seguir |

**Cómo comprobar las decisiones:** lee la tabla «Decisiones para registrar» del archivo del MVP y busca
cada `D-NN` en `docs/DECISIONS.md` (por ejemplo, `MVP01 v2 · D-03`). Las filas marcadas «Reemplazada
por D-NN» no se buscan. Muestra el resultado (encontradas y faltantes) antes del paso 1.

Si el usuario no indica el MVP, busca en `docs/mvps/`: si hay varios, muestra la lista (número, tres
palabras, última versión, estado y si tiene prototipo) y pregunta cuál. Si el archivo del MVP o el
prototipo están "En curso", avisa antes de seguir: las specs saldrían de algo no cerrado.

**Qué OpenSpec usar.** Si el `package.json` del proyecto declara `@fission-ai/openspec`, usa
`npx openspec` en todos los comandos de esta skill: así corre la versión fijada del proyecto y no
otra instalada en la máquina. Si no lo declara, usa `openspec`. Comprueba que responde con
`--version`; si no responde, pide al usuario que corra `npm install` o que instale OpenSpec.

## Avance y retomar

La skill lleva un registro en la carpeta del MVP, junto a su archivo y su prototipo:
`docs/mvps/MVP<NN>-…/specs-v<N>.md`, con la misma versión del archivo del MVP. Guarda en qué paso va
la sesión, para retomarla en otra si se corta o se hace muy larga, y deja la trazabilidad del MVP a
los changes.

```markdown
# Specs · MVP01 · v1

| Campo | Valor |
|---|---|
| Origen | <ruta del archivo del MVP> · <ruta del README del prototipo, o "sin prototipo"> |
| Fecha | AAAA-MM-DD |
| Estado | En curso / Cerrado |

## Avance

| Campo | Valor |
|---|---|
| Paso actual | <1. Aprendizajes … 4. Reporte> |
| Situación | Esperando respuesta / Aprobado, sigue el próximo paso / Completo |
| Pregunta pendiente | <la pregunta hecha al usuario que aún no responde, o —> |
| Última actualización | AAAA-MM-DD HH:MM |

- [ ] 1. Aprendizajes del prototipo
- [ ] 2. Plan de changes
- [ ] 3. Changes: <nombre-1>, <nombre-2>…
- [ ] 4. Reporte

## Aprendizajes
| Aprendizaje | Decisión (incorporar / dejar fuera / nueva versión del MVP) |

## Plan de changes
| Ola | Change | Features | Capacidades | Estado (Pendiente / Creado / Validado) |

## Reporte
```

- **Se crea en el paso 1** y se actualiza en cada paso, no al final. Antes de detenerte en un punto de
  control, deja el avance en "Esperando respuesta", con la pregunta que hiciste. Cada change se marca
  al crearse y al pasar `validate --strict`.
- **Retomar:** al empezar, si el MVP elegido ya tiene un `specs-v<N>.md` con "Estado: En curso",
  ofrece retomarlo. Para retomar, lee el registro (no la conversación anterior) y compáralo con
  `openspec list`: si un change marcado como creado no existe, o existe uno que el registro no
  marca, dilo antes de seguir. Resume en 2 a 4 líneas lo hecho y sigue desde el paso actual. No
  rehagas changes validados salvo que el usuario lo pida.
- Un registro con "Estado: Cerrado" no se modifica; las specs de una nueva versión del MVP van en su
  propio `specs-v<N>.md`.

## Pasos

### 1. Aprendizajes del prototipo

Crea el registro de specs. Muestra cada aprendizaje del README del prototipo y pregunta qué hacer con
él: **incorporarlo** a las
specs (queda como fuente), **dejarlo fuera**, o **volver a `mvp-lean-inception`** para una nueva versión
del MVP si cambia el MVP de fondo. **Punto de control.**

### 2. Plan de changes

Revisa las specs que ya existen (`openspec list --specs`) para no duplicar capacidades. Muestra una
tabla por ola del MVP:

| Ola | Change | Features | Capacidades (nuevas o modificadas) | Requisitos (resumen) |
|---|---|---|---|---|

- **Nombre del change:** `mvp<nn>-ola<n>-<resumen-kebab>`, por ejemplo `mvp01-ola1-registrar-pedido`.
- **Capacidad:** un comportamiento duradero del producto, en kebab-case (p. ej. `registro-de-pedidos`),
  no el nombre de la ola. Si ya existe en `openspec/specs/`, se modifica con su ruta exacta.
- **Si ya hay un change con el mismo prefijo `mvp<nn>-ola<n>-`** (de una versión anterior del MVP):
  si no está archivado, pregunta si se actualiza; si está archivado, crea uno nuevo con deltas
  `MODIFIED` sobre las specs vigentes.

Cuestiona: ¿cada requisito se puede verificar mirando el comportamiento? ¿Algún requisito no sale de
una feature del MVP? **Punto de control.**

### 3. Un change por ola

Para cada ola, en orden:

1. `openspec new change <nombre>`
2. Obtén las plantillas; no inventes formato:
   `openspec instructions proposal --change <nombre> --json` y
   `openspec instructions specs --change <nombre> --json`. Sigue `template`, `instruction` y `context`.
3. **proposal.md:**
   - `## Why`: la propuesta y el resultado esperado del canvas MVP, y los objetivos (O-NN) que mueve.
   - `## What Changes`: qué podrá hacer o ver cada persona, por feature (F-NN), con su journey.
   - `## Capabilities`: las capacidades nuevas y las modificadas.
   - `## Impact`: métricas del canvas que esta ola ayuda a medir y origen: ruta del archivo del MVP y
     del prototipo. Nada de código, APIs ni datos.
4. **specs/<capacidad>/spec.md** (nunca `specs/spec.md` en la raíz): `## ADDED Requirements` para lo
   nuevo, `## MODIFIED Requirements` para lo que cambia en una capacidad existente.
   Si una capacidad nace en una ola y crece en otra, los changes se archivan **en el orden de las olas**:
   un `MODIFIED` sobre una spec que todavía no está en `openspec/specs/` pasa `validate --strict` (con un
   aviso INFO), pero `archive` lo rechaza hasta que se archive la ola que la crea (OpenSpec 2.4.1).
   Anota el orden en el registro y revisa los avisos INFO de `validate`.
5. `openspec validate <nombre> --strict` y corrige hasta que pase (con `npx` si corresponde, ver
   Entrada). Usa `--strict`: sin él, la falta de SHALL/MUST o de pasos GIVEN/WHEN/THEN es solo una
   advertencia.
6. Marca el change en el registro: Creado al crearlo, Validado al pasar.

Muestra el primer change completo y espera la aprobación; los siguientes, con una línea cada uno,
salvo que algo cambie respecto del plan. `openspec status` mostrará `design` y `tasks` pendientes: es
lo esperado.

### 4. Reporte

Escríbelo en la sección "Reporte" del registro y muéstralo: changes creados y resultado de
`validate --strict` (si el proyecto tiene el script `specs:validate`, córrelo también: es lo que
revisa el CI); trazabilidad feature → requisito; aprendizajes incorporados y descartados; pendientes;
contradicciones. Pon el registro en "Estado: Cerrado" y marca el avance como completo. Termina indicando el siguiente paso: el
diseño técnico (`design.md`) y las tareas (`tasks.md`) de cada change.

## La prueba del "qué" (requisitos y escenarios)

- Describe lo que una persona puede hacer o ver y lo que el producto garantiza, en lenguaje del
  negocio.
- El prototipo muestra pantallas, pero las specs no: si un requisito menciona pantallas, botones,
  tablas, campos técnicos, endpoints, frameworks o algoritmos, reescríbelo sin eso.
- Cada escenario sale de un paso del journey y se verifica mirando el comportamiento, sin leer el
  código.

## Formato que exige OpenSpec

Verificado con `openspec` 2.4.1, incluidos `list --specs` y los deltas `MODIFIED`. Encabezados y palabras clave en inglés; el resto, en el idioma del
proyecto.

```markdown
## Purpose

<Para qué existe la capacidad; 50 caracteres o más. Solo en capacidades nuevas.>

## ADDED Requirements

### Requirement: <nombre>
<El sistema SHALL ... / La persona MUST poder ...> (Fuente: F-03 · J-01 · paso 2)

#### Scenario: <nombre>
- **GIVEN** <contexto>
- **WHEN** <acción de la persona>
- **THEN** <resultado observable>
- **AND** <otro resultado observable>
```

- `### Requisito:` se ignora y el change falla.
- `DEBE` en vez de SHALL/MUST, o DADO/CUANDO/ENTONCES en vez de GIVEN/WHEN/THEN, hacen fallar
  `validate --strict`.
- Al menos un `#### Scenario:` por requisito.
- `## MODIFIED Requirements` reemplaza el requisito entero: copia su nombre exacto, el texto completo y
  **todos** los escenarios que tiene hoy en `openspec/specs/<capacidad>/spec.md`, y luego cambia o
  agrega. Si omites un escenario vigente, `validate` falla. Una capacidad modificada no lleva
  `## Purpose`.
- `proposal.md` conserva los encabezados en inglés (`## Why`, `## What Changes`): `openspec show` los
  necesita.
