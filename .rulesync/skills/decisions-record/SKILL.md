---
name: decisions-record
description: >-
  Registra en docs/DECISIONS.md las decisiones de producto de una versión cerrada del MVP (su sección
  «Decisiones para registrar») o del diseño de un change: propone cuáles pasan a ADR-NNN, las escribe con
  la plantilla del starter y anota las que no se registran, con fecha y hora de Chile. Úsala al cerrar una
  versión del MVP, cuando mvp-to-specs diga que faltan decisiones, o cuando el diseño de un change tome una
  decisión que afecta a más de un change. No la uses para los ADR-ST-NNN del starter.
targets: ["*"]
---

# decisions-record

Lleva las decisiones del producto desde donde se toman hasta `docs/DECISIONS.md`, que es lo que lee quien
evalúa el proyecto. **Decide JP:** la skill propone, redacta y registra solo lo que JP confirma.

## Entrada

- **Una versión cerrada del MVP:** `docs/mvps/MVP<NN>-…/MVP<NN>-…-v<N>.md`, sección «Decisiones para
  registrar» (filas `D-NN`). Si JP no dice cuál, usa la última versión con «Estado: Cerrado». Si está «En
  curso», detente: sus decisiones no están confirmadas.
- **O el diseño de un change** (`openspec/changes/<change>/design.md`), cuando una decisión afecta a más
  de un change.

## Reglas

- No inventes: el contexto, las alternativas y sus razones salen de la entrada. Si la fila dice «no se
  discutieron», el ADR lo dice igual. Lo que falte va como `[Pendiente]`, o se le pregunta a JP.
- Cada fila de la entrada termina en `docs/DECISIONS.md` de una de dos formas: como `ADR-NNN` o como «no
  registrada» con su razón. Así `mvp-to-specs` puede comprobar que no falta ninguna.
- Las filas marcadas «Reemplazada por D-NN» no se registran. Si la reemplazada ya tiene ADR, propón
  marcarlo «Reemplazada por ADR-NNN».
- Los `ADR-ST-NNN` no se tocan. Si una decisión choca con uno, detente y avísale a JP.
- Hora de registro: la de Chile, tomada al escribir con `TZ=America/Santiago date '+%Y-%m-%d %H:%M'`. La
  misma hora va en el ADR y en el índice.

## Pasos

1. **Leer.** Lee la tabla de la entrada y busca cada origen (`MVP<NN> v<N> · D-NN`) en
   `docs/DECISIONS.md`. Las que ya están se saltan.
2. **Proponer.** Muestra una tabla con id, decisión, propuesta (ADR o no registrar) y por qué. Pasan a
   ADR las que afectan a más de una feature o fijan una regla de negocio, el modelo de datos, los estados,
   la seguridad o un descarte del alcance; las demás suelen quedar bien en el MVP o en una spec. Agrupa en
   un solo ADR las filas que deciden lo mismo. **Espera la confirmación de JP.**
3. **Escribir cada ADR** con `docs/decisions/adr-template.md`, en `docs/decisions/NNNN-titulo-corto.md`
   (siguiente número libre):
   - `status: Aceptada`, `date:` del día y `decision-makers: JP`.
   - En la línea de metadatos: `Origen: MVP<NN> v<N> · D-NN (<actividad>)` y
     `Registrada: AAAA-MM-DD HH:MM (Chile)`.
   - «Opciones consideradas»: solo las alternativas de la entrada, con la razón de JP.
   - «Reglas para agentes»: verificables. Si la decisión no impone ninguna, escribe «Ninguna».
4. **Actualizar `docs/DECISIONS.md`:** una fila por ADR en «Decisiones del producto», con su origen y la
   hora de registro. Las no registradas van en «Decisiones no registradas», con su razón y la hora.
5. **Verificar:** cada fila de la entrada aparece en `docs/DECISIONS.md`, cada enlace abre su archivo y
   ningún ADR contradice un `ADR-ST-NNN`.
6. **Commit:** todo en uno, en una rama, y propón la fila de `docs/AI-USAGE.md`.

   ```
   docs(decisiones): registrar las decisiones de MVP<NN> v<N>

   Refs: ADR-NNN, ADR-NNN
   Assisted-by: <herramienta>:<modelo>
   ```

## Nunca

- Registrar algo que JP no confirmó.
- Agregar alternativas o razones que no estén en la entrada.
- Editar el archivo del MVP ni un `ADR-ST-NNN`.
