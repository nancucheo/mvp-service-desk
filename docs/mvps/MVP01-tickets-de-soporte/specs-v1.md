# Specs · MVP01 · v1

| Campo | Valor |
|---|---|
| Origen | `docs/mvps/MVP01-tickets-de-soporte/MVP01-tickets-de-soporte-v1.md` · `docs/mvps/MVP01-tickets-de-soporte/prototipo-v1/README.md` |
| Fecha | 2026-12-16 |
| Estado | En curso |

## Avance

| Campo | Valor |
|---|---|
| Paso actual | 3. Changes (ola 1 hecha; olas 2 a 6 quedan en el plan por decisión de JP) |
| Situación | Pausado: el change de la ola 1 está listo para aplicar; el apply se hace en otra sesión, con agy |
| Pregunta pendiente | — |
| Última actualización | 2026-12-16 19:58 |

- [x] 1. Aprendizajes del prototipo
- [x] 2. Plan de changes
- [ ] 3. Changes: mvp01-ola1-entrar-y-crear-ticket (Validado); olas 2 a 6 pendientes
- [x] 4. Reporte (parcial: solo ola 1)

Ajustes pedidos por JP en esta sesión (tiempo: ~55 minutos para specs y código):

- Se hace el plan de las seis olas, pero solo se escribe el change de la ola 1.
- El change de la ola 1 incluye `design.md` y `tasks.md`, aunque esta skill normalmente no los escribe.
- Sin puntos de control salvo lo que bloquee.

## Comprobación de decisiones

Las 23 decisiones de «Decisiones para registrar» de MVP01 v1 están en `docs/DECISIONS.md`:

| D-NN | Dónde |
|---|---|
| D-01 a D-06, D-09 | ADR-001 |
| D-08, D-12 | ADR-002 |
| D-13, D-14, D-15 | ADR-003 |
| D-16 | ADR-004 |
| D-17, D-20, D-21 | ADR-005 |
| D-07, D-10, D-11, D-18, D-19, D-22, D-23 | Decisiones no registradas, con su razón |

Faltantes: ninguna.

## Aprendizajes

| Aprendizaje | Decisión (incorporar / dejar fuera / nueva versión del MVP) |
|---|---|
| Candidato: ¿Patricia necesita ver la demora por período (últimos 7 o 30 días)? Afecta D-05 y F-13 | Dejar fuera (JP): no cambia el MVP; queda como deuda. Falta anotarlo en «Deuda técnica asumida» de `docs/DECISIONS.md` |
| Límite: el prototipo no prueba la adopción frente a correo y planilla (D-10) | Dejar fuera: no cambia el MVP; se mide fuera del producto |
| Límite: con 14 tickets no prueba la legibilidad de la cola sin búsqueda ni filtros a ~1.100 tickets/mes (D-05, D-18) | Dejar fuera: no cambia el MVP; se tiene en cuenta al medir |

## Plan de changes

Todas las olas son MVP (D-22). Los changes se archivan en el orden de las olas: `atencion-de-tickets`
nace en la ola 3 y crece en las 4, 5 y 6, y `dashboard-de-soporte` nace en la 4 y crece en la 6.

| Ola | Change | Features | Capacidades | Requisitos (resumen) | Estado |
|---|---|---|---|---|---|
| 1 | `mvp01-ola1-entrar-y-crear-ticket` | F-01, F-02 | `acceso-simulado` (nueva), `creacion-de-tickets` (nueva) | Entrar como usuario de ejemplo sin contraseña; el perfil define la vista; sin usuario no hay acceso; cambiar de usuario. Catálogo de 7 categorías con tipo ITIL; la categoría precarga la plantilla; crear deja el ticket Abierto, sin responsable, con su evento Crear; datos obligatorios; solo el solicitante crea | Validado |
| 2 | `mvp01-ola2-cola-y-detalle` | F-06, F-04 | `cola-de-tickets` (nueva), `historial-de-tickets` (nueva) | La cola muestra todos los tickets, por estado y del más antiguo al más nuevo, con el responsable a la vista, sin búsqueda ni filtros, solo para agentes. El detalle muestra el ticket y su historial en orden (quién, cuándo, acción, estado y responsable antes y después, nota o motivo); el solicitante ve solo los suyos, en solo lectura | Pendiente |
| 3 | `mvp01-ola3-tomar-y-mis-tickets` | F-07, F-03 | `atencion-de-tickets` (nueva), `mis-tickets` (nueva) | Cualquier agente toma un ticket Abierto: pasa a En progreso con él como responsable y deja su evento; no se toma un ticket que otro ya tomó. «Mis tickets» del solicitante con estado y responsable, solo los suyos | Pendiente |
| 4 | `mvp01-ola4-resolver-y-carga-del-soporte` | F-09, F-12 | `atencion-de-tickets` (ADDED), `dashboard-de-soporte` (nueva) | Resolver exige nota y pasa a Esperando confirmación; si resuelve otro agente, primero se reasigna a él (dos eventos). Dashboard solo para agentes: abiertas por estado, tomadas por agente y sin tomar (ADR-005) | Pendiente |
| 5 | `mvp01-ola5-confirmar-y-reasignar` | F-05, F-11 | `confirmacion-del-solicitante` (nueva), `atencion-de-tickets` (ADDED) | Solo el solicitante del ticket confirma (→ Cerrado) o rechaza con motivo (→ En progreso, mismo responsable). Cualquier agente reasigna un ticket no final a otro agente sin cambiar su estado | Pendiente |
| 6 | `mvp01-ola6-demora-indicadores-soltar-cancelar` | F-13, F-14, F-10 | `dashboard-de-soporte` (ADDED), `atencion-de-tickets` (ADDED) | Demora de creación a confirmar, solo Cerrados, mediana y promedio juntos, sin metas. Desde cada número, la lista de tickets detrás (recortable primero, D-23). Soltar: En progreso → Abierto sin responsable. Cancelar con motivo desde Abierto o En progreso | Pendiente |

## Reporte

**Changes creados**

| Change | `validate --strict` |
|---|---|
| `mvp01-ola1-entrar-y-crear-ticket` (proposal, 2 specs, design, tasks) | Válido |

**Trazabilidad feature → requisito (ola 1)**

| Feature | Requisitos |
|---|---|
| F-01 | `acceso-simulado`: Entrar como un usuario de ejemplo; El perfil define la vista; Sin usuario elegido no hay acceso; Cambiar de usuario |
| F-02 | `creacion-de-tickets`: Catálogo de categorías; La categoría precarga la plantilla; Crear un ticket; Título, descripción y categoría son obligatorios; Solo un solicitante crea tickets; La creación queda registrada |

**Aprendizajes:** ninguno incorporado; los tres quedan fuera (ver «Aprendizajes»).

**Pendientes**

- Changes de las olas 2 a 6 (en el plan, sin escribir).
- Registrados: ADR-006 (sesión simulada con cookie), ADR-007 (modelo de datos) y ADR-008 (nomenclatura,
  nulos y vacíos, con INV-005).
- Anotar la demora por período en «Deuda técnica asumida» de `docs/DECISIONS.md`.

**Contradicciones:** ADR-008 (identificadores en español, decisión de JP) choca con la regla de idioma
de `.rulesync/rules/10-starter.md`, que pide inglés; se corrige en el starter, no desde el producto. El change de la ola 1 incluye `design.md` y `tasks.md` por pedido
de JP, contra la regla de esta skill.

**Siguiente paso:** JP revisa el change de la ola 1, se registran ADR-006 y ADR-007, y se aplica con
`openspec-apply-change`. Las olas 2 a 6 se escriben retomando este registro.
