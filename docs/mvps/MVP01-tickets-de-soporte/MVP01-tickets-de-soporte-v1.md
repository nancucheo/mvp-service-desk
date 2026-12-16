# MVP01 · Tickets de soporte · v1

| Campo | Valor |
|---|---|
| Id | MVP01 |
| Versión | v1 |
| Versión anterior | — |
| Qué cambió | — |
| Fecha | 2026-12-16 |
| Estado | Cerrado |
| Entrada | `docs/ejercicio_tecnico.md` (enunciado + «Supuestos de JP para el MVP»); contexto: `docs/research/INV-001` a `INV-004` |
| Facilitó | JP (asistido por Claude Code:claude-opus-5-5) |

## Avance

| Campo | Valor |
|---|---|
| Paso actual | 10. Showcase |
| Situación | Completo |
| Pregunta pendiente | — |
| Última actualización | 2026-12-16 19:32 |

- [x] Kick-off
- [x] 1. Visión del producto
- [x] 2. Es / No es / Hace / No hace
- [x] 3. Objetivos del producto
- [x] 4. Personas
- [x] 5. Journeys
- [x] 6. Features
- [x] 7. Revisión
- [x] 8. Secuenciador
- [x] 9. Canvas MVP
- [x] 10. Showcase

## Kick-off

- Patrocinador y frase de apertura: JP. Frase: «Que la organización sepa cuántas solicitudes de
  soporte hay abiertas, quién las tiene y qué pasó con cada una» (usuario, sobre la propuesta).
  «CoFake» es solo el nombre ficticio para interfaz y datos de ejemplo (CLAUDE.md · Marca), no forma
  parte de la visión.
- ¿Qué tiene que pasar al final de la sesión para que valga la pena?: diseñar el producto completo
  (alcance mínimo + opcionales elegidos), para prototiparlo e iterar contra el prototipo; recién
  después se parte en olas. Objetivo de tiempo: ~20 minutos (usuario).
- Nombre de la carpeta: `MVP01-tickets-de-soporte` (usuario).
- Entrada (documento o frase): `docs/ejercicio_tecnico.md`.
- Inventario:
  - **Da por hecho:** ~800 personas gestionan soporte por correo y planillas; nadie sabe cuántas
    solicitudes hay abiertas, cuánto demoran ni quién las tiene (enunciado · Contexto).
  - **Alcance mínimo obligatorio:** crear ticket (título, descripción, categoría); el agente ve la cola,
    toma y cambia estado; trazabilidad (qué pasó y cuándo); al menos dos perfiles con vistas distintas
    (enunciado · Alcance mínimo).
  - **Alcance opcional:** a lo más dos de SLA por prioridad, comentarios, adjuntos, notificaciones,
    reasignación, dashboard de métricas, búsqueda y filtros, categorización automática; los descartados
    se explican (enunciado · Alcance opcional).
  - **Restricciones:** 4 a 5 horas; lo que no cabe se deja fuera y se explica; autenticación puede ser
    simulada; despliegue opcional; no se evalúa diseño visual (enunciado · Objetivo y Tus definiciones).
  - **Decisiones ya tomadas (supuestos de JP, enunciado · Supuestos):** web de escritorio; stack del
    starter (ADR-ST-007); mesa de ayuda interna de TI con ITIL, solo incidentes y solicitudes, extensible
    a otras áreas; catálogo de 7 categorías con tipo ITIL derivado y plantilla de descripción; la
    descripción basta para resolver (sin estado de espera por el solicitante); el agente es una persona;
    volumen v1 de 1.100 tickets/mes; estilo ITSM con valores de Carbon v11.
  - **Opcionales elegidos (decisión ya tomada, enunciado · Supuestos «Opcionales»):** dashboard de
    métricas (cuántas abiertas y cuánto demoran, con acceso a los tickets detrás de cada número) y
    reasignación (quién tiene cada ticket; el responsable cambia con frecuencia). Razón: atacan directo
    el problema del contexto. Se descartan los otros seis (D-01 a D-06).
  - **Fuera de alcance:** problemas y cambios ITIL (enunciado · Supuestos, INV-001 §4); optimización
    móvil (enunciado · Supuestos); SLA por prioridad, comentarios, adjuntos, notificaciones, búsqueda y
    filtros, y categorización automática (enunciado · Supuestos «Opcionales»).

## 1. Visión del producto

| Parte | Pregunta guía | Contenido | Fuente |
|---|---|---|---|
| Para (cliente final) | ¿Para quién estás haciendo esto? | Las ~800 personas de la organización que piden soporte de TI, el equipo de soporte que lo atiende y la jefatura de soporte que necesita saber cuántas hay, cuánto demoran y quién las tiene | enunciado · Contexto; Supuestos (TI interno); usuario (jefatura) |
| Quien (problema) | ¿Cuáles son los problemas que quieres resolver? | Piden soporte por correo y planillas, y nadie sabe cuántas solicitudes hay abiertas, cuánto demoran ni quién las tiene | enunciado · Contexto |
| El (nombre) | Nombra tu producto | Service Desk | CLAUDE.md · Reglas del producto |
| Es un (tipo de producto) | ¿Qué tipo de producto es? (aplicación web, app móvil, API o servicio, plataforma interna, integración entre sistemas, bot o asistente conversacional, u otro) | Aplicación web de escritorio | enunciado · Supuestos |
| Que (beneficio clave) | ¿Por qué lo usarías? | Convierte cada solicitud en un ticket con estado, responsable e historial visibles, y muestra cuántas hay abiertas y cuánto demoran | enunciado · Alcance mínimo 2 y 3; Supuestos «Opcionales» |
| A diferencia de | ¿Cuál es la alternativa actual o de la competencia? | Correo y planillas | enunciado · Contexto |
| Nuestro producto (diferencia clave) | ¿En qué se diferencia? | Una sola cola: cada ticket tiene un dueño, un estado y un registro fechado de lo que pasó | enunciado · Alcance mínimo; INV-003 §2 |

> Para las ~800 personas que piden soporte de TI, el equipo que lo atiende y su jefatura, quienes hoy lo gestionan
> por correo y planillas sin saber cuántas solicitudes hay abiertas, cuánto demoran ni quién las tiene,
> el Service Desk es una aplicación web de escritorio que convierte cada solicitud en un ticket con
> estado, responsable e historial visibles, y muestra cuántas hay abiertas y cuánto demoran. A diferencia del correo y las planillas, nuestro producto
> tiene una sola cola donde cada ticket tiene un dueño, un estado y un registro fechado de lo que pasó.

- Cuestionamiento: ¿quién sufre más el problema? → El del contexto (no saber cuántas, cuánto demoran,
  quién las tiene), según el supuesto «Opcionales» (enunciado · Supuestos). ¿Quién mira el dashboard?
  → un tercer perfil, la jefatura de soporte (usuario, D-07). Visión confirmada (usuario).

## 2. Es / No es / Hace / No hace

| Es | No es |
|---|---|
| Mesa de ayuda interna de TI para incidentes y solicitudes de servicio (enunciado · Supuestos) | Gestión de problemas ni de cambios ITIL (enunciado · Supuestos; INV-001 §4) |
| Aplicación web de escritorio (enunciado · Supuestos) | App móvil (enunciado · Supuestos) |
| Una sola cola de tickets con dueño, estado y registro fechado (Visión) | Un canal de conversación con el solicitante: sin comentarios ni adjuntos (D-02, D-03) |
| Dos perfiles con vistas distintas: solicitante y agente; la jefa de soporte es una persona con perfil de agente (enunciado · Alcance mínimo 4; usuario, D-12) | Un sistema de metas de servicio: sin SLA (D-01) |
| Diseñada para 1.100 tickets/mes y extensible a otras áreas (enunciado · Supuestos) | Un sistema con login real: autenticación simulada con «Entrar como» (D-08) |

| Hace | No hace |
|---|---|
| El solicitante crea un ticket con título, descripción y categoría; la categoría precarga una plantilla y deriva el tipo ITIL (enunciado · Alcance mínimo 1; Supuestos «Categorías») | Notificaciones (D-04) |
| El solicitante ve sus tickets y su estado (enunciado · Alcance mínimo 4) | Búsqueda y filtros (D-05) |
| El agente ve la cola, toma un ticket y cambia su estado (enunciado · Alcance mínimo 2) | Categorización automática (D-06) |
| Cualquier agente reasigna el responsable de un ticket no final (enunciado · Supuestos «Opcionales»; D-13) | Estado de espera por información del solicitante (enunciado · Supuestos «La descripción basta») |
| Registra qué pasó con cada ticket, quién y cuándo (enunciado · Alcance mínimo 3) | Campos obligatorios por categoría: solo guías en la plantilla (enunciado · Supuestos «Categorías») |
| Los agentes (entre ellos la jefa de soporte) ven el dashboard: cuántas abiertas, cuánto demoran y quién las tiene, con acceso a los tickets de cada número (enunciado · Supuestos «Opcionales»; usuario, D-12) | Prioridad (D-09) |

- Cuestionamiento: ¿qué nos pedirán que dejamos fuera a propósito? → La prioridad: «la prioridad hoy es
  entender cuántos tickets realmente hay y cuántos están tomados; la prioridad del ticket es un segundo
  paso» (usuario, D-09). Cuadrantes confirmados (usuario).

## 3. Objetivos del producto

| Id | Grupo (título = objetivo) | Ideas agrupadas | Fuente |
|---|---|---|---|
| O-01 | Saber cuántos tickets hay realmente y cuántos están tomados | Cuántas solicitudes hay abiertas; cuántas están tomadas y cuántas esperan en la cola; dashboard con acceso a los tickets de cada número. Señal de cumplimiento (propuesta): la jefatura responde esas dos cifras desde el dashboard, sin planilla | enunciado · Contexto; Supuestos «Opcionales»; usuario (D-09) |
| O-02 | Que cada ticket tenga un responsable conocido en todo momento | Quién tiene cada ticket; tomar desde la cola; reasignar cuando el responsable cambia. Señal (propuesta): ningún ticket en curso sin responsable visible | enunciado · Contexto, Alcance mínimo 2; Supuestos «Opcionales» |
| O-03 | Saber qué pasó con cada ticket | Registro fechado de cada acción (quién, cuándo, qué cambió). Señal: para cualquier ticket se reconstruye su historia completa | enunciado · Alcance mínimo 3; usuario (separado de O-04) |
| O-04 | Saber cuánto demoran los tickets | Tiempo desde la creación hasta la resolución (INV-003 §2). Señal: la jefatura ve la demora en el dashboard | enunciado · Contexto; usuario (separado de O-03) |

- Cuestionamientos: ¿O-03 es objetivo o feature disfrazada? → se separa la demora en O-04 (usuario).
  ¿«Cuántos hay realmente» exige que todo entre por el Service Desk? → el usuario propone medir la
  adopción (tickets en la app vs correo y planilla) → va como métrica del canvas MVP, no como objetivo
  (usuario, D-10). Objetivos confirmados (usuario).

## 3. Objetivos del producto

## 4. Personas

| Id | Nombre | Perfil | Comportamiento | Necesidades | Fuente |
|---|---|---|---|---|---|
| P-01 | María, solicitante (pide un servicio) | Una de las ~800 personas de CoFake; no es de TI; pide un acceso, un equipo o una licencia (solicitud de servicio) | Hoy pide soporte por correo o planilla y no sabe quién tiene su solicitud ni qué pasó con ella | Pedir ayuda en su propio lenguaje (categoría + plantilla), sin saber qué es un incidente; ver en qué estado está su ticket y quién lo tiene | enunciado · Contexto, Supuestos «Categorías»; INV-003 §1 (María) |
| P-04 | Jorge, solicitante (algo dejó de funcionar) | Persona de CoFake, no de TI, a quien le falla un equipo, un sistema o la red (incidente) | Hoy escribe por correo y no sabe si alguien lo tomó | Reportar la falla con la plantilla de su categoría; saber si ya alguien lo tiene y en qué estado va | usuario (nombre y persona); enunciado · Supuestos «Categorías» (tipo Incidente); variante propuesta por la IA |
| P-05 | Camila, solicitante (tiene una duda) | Persona de CoFake, no de TI, con una pregunta (categoría Consulta) | Hoy pregunta por correo y no sabe a quién | Dejar su pregunta en un solo lugar y ver cuándo quedó respondida | usuario (nombre y persona); enunciado · Supuestos «Categorías» (Consulta); variante propuesta por la IA |
| P-02 | Pedro, agente de soporte | Persona del equipo de soporte de TI (no un agente de IA) | Hoy recibe pedidos repartidos entre correo y planillas; el responsable de un pedido cambia con frecuencia (vacaciones, falta de permisos) | Una sola cola; tomar un ticket; avanzar su estado; pasar un ticket a otro agente o devolverlo a la cola (D-13) | enunciado · Alcance mínimo 2, Supuestos «Agente» y «Opcionales»; INV-003 §1 (Pedro, Ana) |
| P-03 | Patricia, jefa de soporte (persona principal) | Dirige el equipo de soporte de TI; usa el perfil de agente (D-12) | Hoy no sabe cuántas solicitudes hay abiertas, cuánto demoran ni quién las tiene | Ver cuántas hay abiertas y tomadas, cuánto demoran y quién las tiene; entrar a los tickets detrás de cada número; redistribuir la carga reasignando o cambiando estados como cualquier agente | enunciado · Contexto; usuario (nombre, D-12, D-13) |

- Cuestionamientos: ¿quién sufre más el problema? → Patricia, la jefatura, es la persona principal
  (usuario). ¿Juntar a las tres solicitantes, que tienen las mismas acciones? → se mantienen separadas
  para que el prototipo pruebe las ramas incidente, solicitud y consulta (usuario). Personas
  confirmadas (usuario).

## 5. Journeys

### Máquina de estados (D-14, D-15)

Un solo workflow para incidentes y solicitudes, con cinco estados. Base: patrón común abierto → resuelto
→ confirmado → cerrado, más cancelado (INV-001 §1 y §4.5); acciones de INV-003 §1. Estado y responsable
son dimensiones separadas (usuario).

| Estado | Significado | Responsable |
|---|---|---|
| Abierto | Nadie lo empezó | Opcional (nadie lo tomó, o se asignó a alguien que aún no empieza) |
| En progreso | Un agente lo está atendiendo | Obligatorio |
| Esperando confirmación | El agente lo resolvió; le toca al solicitante | Obligatorio |
| Cerrado (final) | El solicitante confirmó | Se conserva el último |
| Cancelado (final) | No se atenderá, con motivo | Se conserva el último |

| Acción | Quién | De → a | Exige / efecto |
|---|---|---|---|
| Crear | Solicitante | — → Abierto | Título, descripción, categoría |
| Tomar | Cualquier agente | Abierto → En progreso | Queda como responsable |
| Reasignar | Cualquier agente | Abierto, En progreso o Esperando confirmación → mismo estado | Agente destino; cambia solo el responsable |
| Soltar | Cualquier agente | En progreso → Abierto | Responsable vacío |
| Resolver | Cualquier agente | En progreso → Esperando confirmación | Nota de resolución; si no es el responsable, primero se reasigna a él (dos eventos) |
| Confirmar | Solo el solicitante del ticket | Esperando confirmación → Cerrado | — |
| Rechazar | Solo el solicitante del ticket | Esperando confirmación → En progreso | Motivo |
| Cancelar | Cualquier agente | Abierto o En progreso → Cancelado | Motivo |

Cerrado y Cancelado son finales: si el problema vuelve, se crea un ticket nuevo (usuario). Quedan fuera
(usuario, D-14): «Esperando información del solicitante», «Nuevo»/«Asignado», «Reabierto»,
Pending/On-hold, un workflow por tipo ITIL; y además cierre automático y cancelación por el solicitante
(INV-003 §3, propuesta IA no objetada).

### Trazabilidad (D-16)

Cada acción deja un evento inmutable: quién, cuándo, acción, estado anterior → nuevo, responsable
anterior → nuevo, y la nota o el motivo (INV-003 §2). El detalle del ticket muestra el historial en
orden. El solicitante ve el historial completo de su ticket, en solo lectura: así ve qué pasó, quién lo
tiene y cuándo, que es lo que hoy no sabe (usuario).

### J-01 · María (P-01) · Conseguir un acceso que necesita

| Paso | Qué hace la persona | ¿Contacto con el producto? |
|---|---|---|
| 1 | Necesita acceso a un sistema | No |
| 2 | Entra como María («Entrar como», D-08) | Sí |
| 3 | Elige la categoría «Acceso o cuenta»; la descripción se precarga con la plantilla | Sí |
| 4 | Completa título y descripción, y crea el ticket (Abierto) | Sí |
| 5 | Ve en «Mis tickets» que Pedro lo tomó (En progreso, responsable Pedro) | Sí |
| 6 | Ve que está «Esperando confirmación» y lee la nota de resolución | Sí |
| 7 | Prueba el acceso | No |
| 8 | Confirma: el ticket queda Cerrado | Sí |

### J-02 · Jorge (P-04) · Que le arreglen una falla

| Paso | Qué hace la persona | ¿Contacto con el producto? |
|---|---|---|
| 1 | Su equipo falla | No |
| 2 | Entra como Jorge y crea el ticket en «Falla de equipo» con la plantilla | Sí |
| 3 | Ve si alguien lo tomó y quién | Sí |
| 4 | Ve que está «Esperando confirmación» y lee la nota | Sí |
| 5 | Prueba y el equipo sigue fallando | No |
| 6 | Rechaza con motivo: vuelve a En progreso con el mismo agente | Sí |
| 7 | Más tarde confirma: Cerrado | Sí |

### J-03 · Camila (P-05) · Resolver una duda

| Paso | Qué hace la persona | ¿Contacto con el producto? |
|---|---|---|
| 1 | Entra como Camila y crea el ticket en «Consulta» con su pregunta | Sí |
| 2 | Ve que está «Esperando confirmación»; la respuesta es la nota de resolución (no hay comentarios, D-02) | Sí |
| 3 | Confirma: Cerrado | Sí |

### J-04 · Pedro (P-02) · Atender la cola

| Paso | Qué hace la persona | ¿Contacto con el producto? |
|---|---|---|
| 1 | Entra como Pedro y ve la cola (tickets Abiertos, del más antiguo al más nuevo) | Sí |
| 2 | Abre un ticket, lee la descripción y lo toma | Sí |
| 3 | Ve en la cola cuáles tiene él (columna responsable, D-18) | Sí |
| 4 | Hace el trabajo | No |
| 5 | Resuelve con nota de resolución | Sí |
| 6 | Alternativas: lo pasa a Ana (reasignar), lo devuelve a la cola (soltar) o lo cancela con motivo | Sí |

### J-05 · Patricia (P-03) · Saber cómo está el soporte

| Paso | Qué hace la persona | ¿Contacto con el producto? |
|---|---|---|
| 1 | Entra como Patricia (perfil agente) y ve el dashboard | Sí |
| 2 | **Dolor.** Lee cuántas hay abiertas por estado, cuáles están tomadas y por quién, y cuáles no están tomadas | Sí |
| 3 | **Dolor.** Lee cuánto demoran: mediana y promedio de creación → confirmar (D-20) | Sí |
| 4 | Hace clic en un número y ve la lista de tickets detrás | Sí |
| 5 | Abre un ticket y ve su historial | Sí |
| 6 | Decide redistribuir la carga: reasigna o cambia estados como cualquier agente (D-13) | Sí |

- Cuestionamientos: ¿en qué paso está el dolor? → J-05 pasos 2 y 3 (usuario, D-17). ¿Confirmación del
  solicitante o cierre directo del agente? → con confirmación (usuario, D-14). Journeys confirmados con
  esos ajustes (usuario).

## 6. Features

Cada acción deja su evento (D-16); no es una feature aparte.

| Id | Feature | Journey y paso (J-01 · 2) | Objetivo o necesidad | Fuente |
|---|---|---|---|---|
| F-01 | Entrar como un usuario de ejemplo de CoFake (solicitante o agente) | J-01 · 2; J-05 · 1 | Perfiles con vistas distintas | enunciado · Alcance mínimo 4; D-08, D-12 |
| F-02 | Crear un ticket eligiendo la categoría, que precarga la plantilla y deriva el tipo ITIL | J-01 · 3–4; J-02 · 2; J-03 · 1 | O-01; P-01, P-04, P-05 | enunciado · Alcance mínimo 1; Supuestos «Categorías» |
| F-03 | Ver «Mis tickets» (solicitante) con estado y responsable | J-01 · 5; J-02 · 3 | O-02; P-01, P-04 | enunciado · Contexto; D-16 |
| F-04 | Ver el detalle de un ticket con su historial (solo lectura para el solicitante) | J-01 · 6; J-03 · 2; J-05 · 5 | O-03 | enunciado · Alcance mínimo 3; D-16 |
| F-05 | Confirmar o rechazar con motivo la resolución | J-01 · 8; J-02 · 6–7; J-03 · 3 | O-03, O-04; P-04 | D-14 |
| F-06 | Cola de todos los tickets ordenada por estado (y por antigüedad dentro de cada estado), con el responsable de cada uno; sin búsqueda ni filtros (D-05) | J-04 · 1; J-05 · 6 | O-01, O-02; P-02, P-03 | enunciado · Alcance mínimo 2; usuario (D-18) |
| F-07 | Tomar un ticket | J-04 · 2 | O-02 | enunciado · Alcance mínimo 2; D-14 |
| F-09 | Resolver un ticket con nota de resolución | J-04 · 5; J-03 · 2 | O-04 | enunciado · Alcance mínimo 2; D-14 |
| F-10 | Soltar un ticket o cancelarlo con motivo | J-04 · 6 | O-01, O-02 | D-14, D-15 |
| F-11 | Reasignar un ticket no final a otro agente | J-04 · 6; J-05 · 6 | O-02; P-03 | enunciado · Supuestos «Opcionales»; D-13, D-15 |
| F-12 | Dashboard: abiertas por estado, tomadas por agente y sin tomar | J-05 · 2 | O-01, O-02; P-03 | enunciado · Supuestos «Opcionales»; D-17, D-21 |
| F-13 | Dashboard: cuánto demoran (creación → confirmar, solo Cerrados; mediana y promedio) | J-05 · 3 | O-04; P-03 | D-17, D-20 |
| F-14 | Desde un número del dashboard, ver la lista de tickets detrás | J-05 · 4 | O-01; P-03 | enunciado · Supuestos «Opcionales» |

F-08 («Mis tickets asignados» del agente) se eliminó y su id queda libre (D-19). J-04 · 3 se cubre con
la cola (F-06).

- Cuestionamientos: ¿la cola incluye los Abiertos ya asignados? → la cola muestra todos los tickets,
  ordenados por estado, con el responsable a la vista; Patricia también redistribuye desde ahí (usuario,
  D-18). ¿Se puede validar alguna sin construirla? → F-08 sale (usuario, D-19). Features confirmadas
  (usuario).
## 7. Revisión

Puntajes propuestos por la IA y confirmados por el usuario, con los cambios de F-12 y F-13.

| Feature (id) | Color | E (1–3) | $ (1–3) | ♥ (1–3) | Razón (propuesta IA) |
|---|---|---|---|---|---|
| F-01 | Verde | 1 | 1 | 1 | Selector de usuarios de ejemplo; habilita todo, pero no aporta valor por sí sola |
| F-02 | Verde | 2 | 3 | 3 | Corazón del alcance mínimo; la plantilla por categoría suma algo de trabajo |
| F-03 | Verde | 1 | 2 | 3 | Lista simple; es lo que hoy el solicitante no tiene |
| F-04 | Amarillo | 2 | 3 | 2 | Eventos inmutables, dos eventos al resolver por otro agente; es la trazabilidad que pide el enunciado |
| F-05 | Verde | 1 | 2 | 2 | Dos transiciones simples; cierra el ciclo con el solicitante |
| F-06 | Verde | 1 | 3 | 2 | Una tabla ordenada; es donde se ve quién tiene cada ticket |
| F-07 | Verde | 1 | 3 | 2 | Una transición; responde «quién lo tiene» |
| F-09 | Amarillo | 2 | 2 | 2 | La regla «si resuelve otro, primero se reasigna» agrega un caso |
| F-10 | Verde | 1 | 1 | 1 | Dos transiciones; caminos alternativos |
| F-11 | Verde | 1 | 2 | 2 | Cambia solo el responsable, en tres estados |
| F-12 | Verde | 2 | 3 | 2 | Conteos simples con definiciones fijadas: abierta, tomada y sin tomar (usuario, D-21) |
| F-13 | Verde | 2 | 3 | 1 | Regla de demora fijada: creación → confirmar, solo Cerrados, mediana y promedio (usuario, D-20) |
| F-14 | Verde | 2 | 2 | 2 | Lista de tickets por número; reutiliza la tabla de la cola |

- Cuestionamientos: ¿cómo se mide la demora con rechazos? → creación hasta confirmar (D-20). ¿Por qué $1
  para F-01 y F-10? → confirmado: soltar lo cubre casi entero reasignar y cancelar se usa poco (solo
  saca de abiertas lo que no va); igual van porque son parte de la máquina de estados (usuario).

## 8. Secuenciador

Dependencias supuestas (propuesta IA): F-04, F-06 y F-12 ← F-02; F-03 ← F-02; F-07 ← F-06; F-09 ← F-07;
F-05 ← F-09 y F-03; F-10 ← F-07; F-11 ← F-06; F-13 ← F-05; F-14 ← F-12. F-01 se necesita para las
vistas por perfil, no para crear (se puede crear con un solicitante fijo).

| Ola | Features (ids) | ≤3 | ≤1 roja | 3 tarjetas no todas amarillas o rojas | E ≤5 | $ ≥4 | ♥ ≥4 | Dependencias en olas previas | MVP / incremento |
|---|---|---|---|---|---|---|---|---|---|
| 1 | F-01, F-02 | ✓ (2) | ✓ (0) | n/a | ✓ 3 | ✓ 4 | ✓ 4 | ✓ sin dependencias | MVP |
| 2 | F-06, F-04 | ✓ (2) | ✓ (0) | n/a | ✓ 3 | ✓ 6 | ✓ 4 | ✓ F-02 en ola 1 | MVP |
| 3 | F-07, F-03 | ✓ (2) | ✓ (0) | n/a | ✓ 2 | ✓ 5 | ✓ 5 | ✓ F-06 en 2, F-02 en 1 | MVP |
| 4 | F-09, F-12 | ✓ (2) | ✓ (0) | n/a | ✓ 4 | ✓ 5 | ✓ 4 | ✓ F-07 en 3, F-02 en 1 | MVP |
| 5 | F-05, F-11 | ✓ (2) | ✓ (0) | n/a | ✓ 2 | ✓ 4 | ✓ 4 | ✓ F-09 en 4, F-03 en 3, F-06 en 2 | MVP |
| 6 | F-13, F-14, F-10 | ✓ (3) | ✓ (0) | ✓ todas verdes | ✓ 5 | ✓ 6 | ✓ 4 | ✓ F-05 en 5, F-12 en 4, F-07 en 3 | MVP |

Alcance mínimo del enunciado: crear (ola 1), cola y trazabilidad (ola 2), tomar y vista del solicitante
(ola 3), cambiar estado con resolver (ola 4). Con las seis reglas no cabe en una sola ola: son 7
tarjetas y una cadena de dependencias F-02 → F-06 → F-07 → F-09.

- Primera feature: F-01 «Entrar como», como dependencia dura de todo, y enseguida F-02, en la ola 1
  (usuario). Ver contradicción C-01.
- MVP = olas 1 a 6: todo el producto es el MVP y las olas fijan el orden de construcción. No se relajan
  las reglas. Lo que no alcance a construirse se corta por olas completas (nada a medias) y queda como
  deuda en DECISIONS.md, no como incremento. Dentro de cada ola, primero el núcleo y después lo
  recortable (usuario, D-22).
- Cuestionamientos: ¿la primera ola deja aprender algo por sí sola? → no se discutió. Con la mitad del
  tiempo, ¿qué sacarías? → F-14: Patricia llega a los tickets desde la cola, que ya muestra el
  responsable, y la demora (O-04) se sigue cumpliendo con F-13 (usuario, D-23). Ver contradicción C-02.

## 9. Canvas MVP

El usuario pidió cerrar sin revisar el canvas en la sesión: se arma con lo ya decidido, y lo que la
entrada no trae queda [Pendiente].

| Bloque | Pregunta | Contenido |
|---|---|---|
| Propuesta | ¿Cuál es la propuesta de este MVP? | Un Service Desk web donde cada solicitud de soporte de TI es un ticket con estado, responsable e historial, y la jefa de soporte ve cuántas hay abiertas, quién las tiene y cuánto demoran (Visión) |
| Personas segmentadas | ¿Para quién es? ¿Se puede probar con un grupo menor? (ids P-NN) | P-01, P-04, P-05 (solicitantes), P-02 (agente), P-03 (Patricia, persona principal). Grupo menor para probar: [Pendiente] |
| Journeys | ¿Qué journeys mejora este MVP? (ids J-NN) | J-01, J-02, J-03, J-04, J-05 |
| Features | ¿Qué construimos? ¿Qué acciones se simplifican o mejoran? (ids F-NN) | F-01 a F-14, sin F-08 (D-19), en las olas 1 a 6 (D-22) |
| Resultado esperado | ¿Qué aprendizaje o resultado buscamos? | Que Patricia responda cuántas solicitudes hay abiertas, cuántas están tomadas y por quién, y cuánto demoran, sin planilla (O-01 a O-04) |
| Métricas | ¿Cómo medimos los resultados de este MVP? | Adopción: tickets en el Service Desk / (tickets en el Service Desk + solicitudes por correo y planilla), con el denominador contado fuera del producto (D-10; cómo contarlo: [Pendiente]). Señales de O-01 a O-04 (sección 3). Valores que harían cambiar de rumbo: [Pendiente] |
| Costo y cronograma | ¿Cuál es el costo y la fecha esperados? ¿Cuándo miramos los datos? ¿Hay restricciones de fecha? | Tiempo del ejercicio: 4 a 5 horas (enunciado · Objetivo); orden de construcción por olas 1 a 6; recorte por olas completas, primero F-14 (D-22, D-23). Fecha de entrega y cuándo mirar los datos: [Pendiente] |

## 10. Showcase

- **Visión:** para las ~800 personas que piden soporte de TI, el equipo que lo atiende y su jefa, el
  Service Desk es una aplicación web de escritorio que convierte cada solicitud en un ticket con estado,
  responsable e historial visibles, y muestra cuántas hay abiertas y cuánto demoran; a diferencia del
  correo y las planillas, tiene una sola cola donde cada ticket tiene dueño, estado y registro fechado.
- **Objetivos:** O-01 cuántos hay y cuántos están tomados; O-02 responsable conocido; O-03 qué pasó con
  cada ticket; O-04 cuánto demoran.
- **Perfiles:** solicitante y agente; Patricia, la jefa, usa el perfil de agente (D-12). Autenticación
  simulada con «Entrar como» (D-08).
- **Estados:** Abierto, En progreso, Esperando confirmación, Cerrado, Cancelado; un solo workflow, con
  confirmación del solicitante; responsable separado del estado (D-14, D-15).
- **Trazabilidad:** evento inmutable por acción, historial visible también para el solicitante (D-16).
- **Opcionales:** dashboard de métricas y reasignación; seis descartados (D-01 a D-06).
- **Canvas MVP y secuenciador:** secciones 8 y 9; MVP = olas 1 a 6 (D-22).
- **Decisiones para registrar:** D-01 a D-23 (D-07 y D-11 reemplazadas).
- **Parking lot:** ver sección.
- **Pendientes:** grupo menor para probar, cómo contar el denominador de la adopción, valores de las
  métricas que harían cambiar de rumbo, fecha de entrega.
- **Contradicciones (no resueltas):**
  - C-01: el usuario declara F-01 «dependencia dura de todo» y la deja en la misma ola que F-02; la regla
    6 pide que una dependencia vaya en una ola anterior, y el usuario no relaja las reglas. El
    secuenciador se armó suponiendo que F-02 no depende de F-01 (se puede crear con un solicitante
    fijo). F-01 sola en una ola no cumple $ ≥4 ni ♥ ≥4.
  - C-02: D-22 corta por olas completas, pero el plan de recorte (D-23) saca F-14 sola, que comparte la
    ola 6 con F-13 y F-10. Además, el usuario citó la demora como O-02; en este archivo es O-04.
- **Siguientes pasos:** prototipar los journeys J-01 a J-05 con `mvp-prototype` sobre
  `docs/mvps/MVP01-tickets-de-soporte/MVP01-tickets-de-soporte-v1.md`, y registrar D-01 a D-23 en
  `docs/DECISIONS.md` con `decisions-record` antes de escribir specs (`mvp-to-specs` lo comprueba).

## Decisiones para registrar

Se cita desde fuera como `MVP01 v1 · D-NN`.

| Id | Decisión | Sale de (actividad · id) | Alternativas discutidas y por qué se descartaron | Afecta a (F-NN, J-NN) |
|---|---|---|---|---|
| D-01 | Se descarta el opcional SLA por prioridad | Kick-off · enunciado · Supuestos «Opcionales» | Incluirlo: hoy el problema es saber cuántas hay y cuánto demoran; fijar metas viene después de medir | Ninguna feature (descarte); F-13 mide demora sin metas |
| D-02 | Se descarta el opcional comentarios en el ticket | Kick-off · enunciado · Supuestos «Opcionales» | Incluirlo: el problema no es el historial de la conversación sino quién tiene el ticket; la reasignación aporta más | F-05, F-09 (la nota y el motivo son el único texto); J-03 |
| D-03 | Se descarta el opcional adjuntos | Kick-off · enunciado · Supuestos «Opcionales» | Incluirlo: mismo criterio que los comentarios (D-02) | F-02 |
| D-04 | Se descarta el opcional notificaciones | Kick-off · enunciado · Supuestos «Opcionales» | Incluirlo: cumplen una función posterior («avísame cuando cambie»); hoy falta un paso antes | F-03 (el solicitante consulta, no recibe avisos) |
| D-05 | Se descarta el opcional búsqueda y filtros | Kick-off · enunciado · Supuestos «Opcionales» | Incluirlo: el acceso desde el dashboard a los tickets cubre la necesidad de ver el detalle | F-06, F-14 |
| D-06 | Se descarta el opcional categorización automática | Kick-off · enunciado · Supuestos «Opcionales» | Incluirlo: se necesitan datos antes de automatizar (el solicitante ya elige la categoría y no se sabe cuántos tickets se clasifican mal); hacerlo bien con IA exige un set de evaluación y un plan de respaldo que no caben en el tiempo del ejercicio | F-02 |
| D-07 | Reemplazada por D-12. (Era: hay un tercer perfil, la jefatura de soporte, que mira el dashboard) | 1. Visión del producto | Que el agente mire el dashboard y quedarse con dos perfiles: el usuario eligió la jefatura (razón no indicada; el supuesto «Opcionales» pone el foco en saber cuántas hay, cuánto demoran y quién las tiene) | — |
| D-08 | La autenticación es simulada: una pantalla «Entrar como» con usuarios de ejemplo de CoFake por perfil, sin contraseña; el perfil del usuario elegido define su vista y sus permisos | 2. Es / No es / Hace / No hace | Login real: no se discutió (el enunciado permite simularla) | F-01; todos los journeys |
| D-09 | La v1 no tiene prioridad de ticket | 2. Es / No es / Hace / No hace | Incluir prioridad (impacto × urgencia, INV-001 §2): la prioridad hoy es entender cuántos tickets realmente hay y cuántos están tomados; la prioridad del ticket es un segundo paso, después de saber cuántos existen (usuario). Además, sin SLA (D-01) no dispara nada | F-02, F-06 |
| D-10 | La adopción (tickets en el Service Desk frente a solicitudes que siguen llegando por correo o planilla) se mide como métrica del canvas MVP, con una cuenta hecha fuera del producto; no es un objetivo y no agrega features | 3. Objetivos del producto | Hacerla objetivo O-05, con una feature para aumentarla (el agente crea un ticket a nombre de quien escribió por correo): el usuario la eligió como métrica (razón no indicada); la feature sería alcance nuevo | Canvas · Métricas |
| D-11 | Reemplazada por D-13. (Era: reasignan el agente, sus propios tickets, y la jefatura, cualquiera) | 4. Personas | Solo el agente o solo la jefatura: el usuario eligió ambos (razón no indicada) | — |
| D-12 | El sistema tiene dos perfiles: solicitante y agente. Patricia, la jefa de soporte, es una persona con perfil de agente; el dashboard está en la vista de agente | 5. Journeys | Tercer perfil de jefatura (D-07): el usuario lo reemplazó (razón no indicada) | F-01, F-12, F-13, F-14; J-05 |
| D-13 | Cualquier agente ejecuta las acciones de agente (tomar, soltar, resolver, cancelar, reasignar) sobre cualquier ticket no final, sea o no su responsable. Si resuelve otro agente, primero pasa a ser responsable (evento de reasignación y luego de resolución), para que el responsable final diga quién lo resolvió. Confirmar y Rechazar son solo del solicitante del ticket | 5. Journeys | Reasignan el agente (sus tickets) y la jefatura (cualquiera), D-11: reemplazada al eliminar el perfil de jefatura | F-07, F-09, F-10, F-11; J-04, J-05 |
| D-14 | Máquina de estados: un solo workflow para incidentes y solicitudes, con cinco estados (Abierto, En progreso, Esperando confirmación, Cerrado, Cancelado) y confirmación del solicitante. Cerrado y Cancelado son finales: si el problema vuelve, se crea un ticket nuevo. Razón: es el patrón común de las herramientas revisadas (INV-001 §1); sin confirmación «resuelto» lo declara solo el agente, y sin comentarios rechazar es el único canal de vuelta del solicitante | 5. Journeys | Cierre directo del agente sin confirmación: ver razón. «Esperando información del solicitante»: la descripción basta y sin comentarios no hay cómo pedirla. «Nuevo»/«Asignado»: el responsable es un campo aparte. «Reabierto»: rechazar es una acción que vuelve a En progreso. Pending/On-hold: sirven para pausar un SLA, descartado (D-01). Un workflow por tipo ITIL: más costo sin beneficio en la v1; es la primera respuesta para escalar a 5 áreas. Cierre automático y cancelación por el solicitante (INV-003 §3): fuera, no se discutieron más | F-05, F-07, F-09, F-10; J-01, J-02, J-03, J-04 |
| D-15 | Estado y responsable son dimensiones separadas: Abierto admite responsable opcional; En progreso y Esperando confirmación lo exigen; Cerrado y Cancelado conservan el último. Reasignar vale en cualquier estado no final y no mueve el estado; Soltar deja el responsable vacío y vuelve a Abierto | 5. Journeys | Abierto siempre sin responsable y reasignar solo en En progreso (propuesta IA): el usuario la ajustó | F-06, F-07, F-10, F-11 |
| D-16 | Trazabilidad: cada acción deja un evento inmutable (quién, cuándo, acción, estado y responsable antes y después, nota o motivo); el detalle muestra el historial y el solicitante ve el de su ticket completo, en solo lectura, porque es justo lo que hoy no sabe | 5. Journeys | Que el solicitante vea solo estado y responsable: no se discutió en detalle | F-03, F-04; todas las acciones |
| D-17 | El dashboard responde el dolor de J-05 pasos 2 y 3: abiertas por estado, cuáles están tomadas y por quién, cuáles no están tomadas, y cuánto demoran | 5. Journeys | no se discutieron | F-12, F-13, F-14; J-05 |
| D-18 | La cola del agente muestra todos los tickets, ordenada por estado y, dentro de cada estado, del más antiguo al más nuevo, con el responsable a la vista. Es donde se ve quién tiene cada ticket y desde donde Patricia redistribuye la carga. Ordenar por estado es parte de «ver la cola»; no hay búsqueda de texto libre ni filtros (D-05) | 6. Features | Cola solo de Abiertos (propuesta IA): en la operación hay que ver quién tiene cada ticket y actuar sobre los que no son propios | F-06, F-07, F-10, F-11; J-04, J-05 |
| D-19 | Se descarta «Mis tickets asignados» del agente (F-08): la cola con el responsable a la vista cubre esa necesidad, y el dashboard muestra los tomados por agente | 6. Features | Mantener F-08 (propuesta IA): redundante con D-18 | J-04 · 3 |
| D-20 | Demora: desde la creación hasta el evento confirmar, solo para tickets Cerrados. Los Cancelados no cuentan para la demora, sí para el volumen; los no cerrados se ven en F-12 como pendientes. Rechazar o soltar no reinicia nada: el ticket cuenta una vez con todos sus tramos; reasignar no afecta el tiempo; el tiempo en Esperando confirmación entra. Reloj corrido 24/7. Se muestran mediana y promedio lado a lado. Razón: la demora que vive el solicitante termina cuando confirma que quedó resuelto, no cuando el agente dice que lo resolvió | 7. Revisión | Hasta la primera resolución, o hasta la última (propuesta IA): no es la demora que vive el solicitante. Excluir el tiempo en Esperando confirmación (INV-003 §2): el usuario lo incluye. Horario hábil: va con SLA, descartado (D-01) | F-13; J-05 · 3 |
| D-21 | Definiciones del dashboard: «abierta» es todo ticket no final (Abierto, En progreso, Esperando confirmación), contado por estado; «tomada» es un no final con responsable, contado por agente; «sin tomar» es un no final sin responsable | 7. Revisión | no se discutieron | F-12, F-14; J-05 · 2 |
| D-22 | Todo el producto (olas 1 a 6) es el MVP; las olas fijan el orden de construcción, empezando por F-01 y F-02. No se relajan las reglas del secuenciador. Lo que no alcance a construirse se corta por olas completas (nada a medias) y queda como deuda en DECISIONS.md, no como incremento. Dentro de cada ola, primero el núcleo y después lo recortable | 8. Secuenciador | (a) MVP = olas 1 a 4 e incrementos 5 y 6 (recomendación IA) y (b) relajar la regla 1 para una ola 1 con todo el alcance mínimo: el usuario quiere diseñar y probar el producto completo antes de partirlo (Kick-off) y no relaja las reglas | Todas las features; J-01 a J-05 |
| D-23 | Plan de recorte: con la mitad del tiempo, sale F-14 «Ir a los tickets». Patricia llega a los tickets desde la cola, que ya muestra el responsable, y la demora (O-04) se sigue cumpliendo con F-13 | 8. Secuenciador | no se discutieron | F-14; J-05 · 4 |

## Parking lot

| Tema | Actividad en que surgió |
|---|---|
| Canvas MVP armado sin revisión en la sesión (el usuario pidió cerrar) | 9. Canvas MVP |
| El agente crea un ticket a nombre de un solicitante que escribió por correo (aumentaría la adopción) | 3. Objetivos del producto |
| Cómo se cuentan las solicitudes que siguen llegando por correo y planilla (denominador de la adopción) | 3. Objetivos del producto |
| Iterar el MVP contra el prototipo antes de partirlo en olas (proceso, no feature) | Kick-off |
| Escala a 50.000 tickets/mes y 5 áreas (entregable de DECISIONS.md, no feature) | Kick-off |
| AI-USAGE.md y estrategia de calidad (entregables, no features) | Kick-off |

## Glosario

| Término | Definición | Fuente |
|---|---|---|
| Ticket | Solicitud de soporte con título, descripción y categoría | enunciado · Alcance mínimo |
| Solicitante | Persona de la organización que crea un ticket | enunciado · Alcance mínimo |
| Agente | Persona con rol de agente de soporte (no un agente de IA) que atiende tickets | enunciado · Supuestos |
| Cola | Lista de tickets que ve el agente para tomar | enunciado · Alcance mínimo |
| Categoría | Opción en lenguaje del solicitante; deriva el tipo ITIL y precarga una plantilla de descripción | enunciado · Supuestos; INV-001 §2 |
| Tipo ITIL | Incidente o Solicitud de servicio, derivado de la categoría | INV-001 §2 |
| Dashboard de métricas | Vista con cuántos tickets hay abiertos y cuánto demoran, con acceso a los tickets detrás de cada número | enunciado · Supuestos «Opcionales» |
| Reasignación | Cambiar el responsable de un ticket ya tomado, porque el responsable cambia con frecuencia | enunciado · Supuestos «Opcionales» |
| Perfil | Conjunto de vistas y permisos de un usuario: solicitante o agente | enunciado · Alcance mínimo 4; usuario (D-12) |
| Responsable | Agente asignado a un ticket; dimensión separada del estado | usuario (D-15) |
| Evento | Registro inmutable de una acción sobre un ticket: quién, cuándo, acción, estado y responsable antes y después, nota o motivo | INV-003 §2; usuario (D-16) |
| Estados | Abierto, En progreso, Esperando confirmación, Cerrado (final), Cancelado (final) | usuario (D-14) |
| Demora | Tiempo desde la creación hasta confirmar, solo de tickets Cerrados, reloj corrido; se muestra mediana y promedio | usuario (D-20) |
| Abierta / tomada / sin tomar | No final / no final con responsable / no final sin responsable | usuario (D-21) |
