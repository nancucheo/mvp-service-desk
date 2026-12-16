# Ejercicio técnico

> Transcripción fiel del PDF recibido (1 página). Sin cambios de contenido.

## Objetivo

Este ejercicio busca entender cómo tomas decisiones de producto, arquitectura y delivery, y cómo trabajas con herramientas de desarrollo asistido por IA. No se busca un producto terminado ni volumen de código.

**Tiempo sugerido:** 4 a 5 horas. Está diseñado para no exceder ese rango. Si algo te toma más, déjalo fuera y explica por qué.

## Contexto

Una organización de ~800 personas necesita reemplazar su gestión de solicitudes de soporte, hoy repartida entre correo y planillas. Nadie sabe cuántas solicitudes hay abiertas, cuánto demoran ni quién las tiene.

Se te pide construir la primera versión de un sistema de tickets.

## Alcance mínimo obligatorio

1. Un solicitante puede crear un ticket (título, descripción, categoría).
2. Un agente de soporte puede ver la cola de tickets, tomar uno y cambiar su estado.
3. Existe trazabilidad: se puede saber qué pasó con un ticket y cuándo.
4. Existen al menos dos perfiles con vistas distintas (solicitante / agente).

## Alcance opcional (elige a lo más dos y descarta el resto, *explica cuál descartaste y por qué*)

SLA por prioridad · comentarios en el ticket · adjuntos · notificaciones · reasignación · dashboard de métricas · búsqueda y filtros · categorización automática.

## Tus definiciones

Stack, modelo de datos, estados del ticket, autenticación (puede ser simulada), despliegue o local. La interfaz debe ser funcional y clara; no se evalúa diseño visual.

## Entregables

1. **Repositorio** con el código y las instrucciones para levantarlo.
2. **DECISIONS.md**:
   - Modelo de datos y por qué.
   - Máquina de estados del ticket y por qué esos estados.
   - Qué dejaste fuera del alcance opcional y con qué criterio.
   - Qué romperías o rediseñarías si esto tuviera que escalar a 50.000 tickets/mes y 5 áreas distintas de soporte.
   - Qué deuda técnica asumiste conscientemente.
3. **AI-USAGE.md**: qué herramientas de IA usaste, cómo estructuraste el contexto o las reglas del proyecto, qué delegaste completo al agente, dónde tuviste que intervenir y por qué, y qué salida del agente rechazaste.
4. **Estrategia de calidad:** no esperamos cobertura completa. Esperamos que nos digas qué probaste, qué no, y cómo decidiste dónde poner el esfuerzo de testing.

## Supuestos de JP para el MVP (agregados; no son parte del PDF)

Lo que el enunciado no define y se decidió suponer, a partir de las investigaciones de `docs/research/`.
Se registran en `docs/DECISIONS.md` (sección «Supuestos»).

- **Aplicación web de escritorio:** se asumió que la aplicación es web y pensada para escritorio; no se
  optimiza para móvil.
- **Stack:** se asumió el del starter: Python (FastAPI) en el backend y React + TypeScript en el front, en
  un Worker de Cloudflare con D1 (ADR-ST-007).
- **Soporte interno de TI con prácticas ITIL:** se asumió que «reemplazar su gestión de solicitudes de
  soporte» es una mesa de ayuda interna, empezando por soporte de TI. La v1 cubre incidentes y solicitudes
  de servicio; problemas y cambios quedan fuera porque son procesos internos del equipo (INV-001 §4). El
  diseño debe permitir sumar después otras áreas de soporte.
- **Categorías:** se asumió que el solicitante elige una categoría en su propio lenguaje y que el tipo ITIL
  se deriva de ella (INV-001 §2). Cada categoría tiene una descripción por defecto: al elegirla, el campo
  de descripción se precarga con una plantilla que el solicitante completa o edita. Lo que cambia por
  categoría son guías, no campos obligatorios (INV-001 §3 y §4). Catálogo inicial:

  | Categoría | Tipo ITIL | Descripción por defecto (plantilla) |
  |---|---|---|
  | Falla de equipo | Incidente | Equipo, qué falla, desde cuándo, a quiénes afecta |
  | Falla de sistema o aplicación | Incidente | Sistema, pasos para reproducir, mensaje de error, a quiénes afecta |
  | Red, correo o conectividad | Incidente | Ubicación, qué no funciona, desde cuándo |
  | Acceso o cuenta | Solicitud | Sistema, usuario, permiso requerido, jefatura que aprueba |
  | Equipo nuevo o periférico | Solicitud | Tipo, modelo, justificación |
  | Software o licencia | Solicitud | Software, versión, cantidad de licencias |
  | Consulta | Solicitud | Pregunta |

- **La descripción basta para resolver:** se asumió que la descripción del ticket trae toda la información
  necesaria (qué se necesita, pasos para reproducir, etc.). Por eso la v1 no necesita un estado de espera
  por información del solicitante.
- **«Agente» es una persona:** se asumió que el agente es una persona con rol de agente de soporte, no un
  agente de IA. El enunciado le da un perfil con vista propia y la acción de cambiar estados.
- **Volumen:** se asumió que la v1 se diseña para 1.100 tickets al mes, el techo de lo que generan unas
  800 personas según benchmarks (entre ~330 y ~1.100). Los 50.000 al mes del enunciado son un escenario de
  escala, entre 45 y 150 veces la carga actual. Entre 55% y 80% de los tickets llega en horario hábil
  (21 días, 9 horas); a 50.000 al mes, la hora peak recibe entre 342 y 696 tickets, unos 0,2 por segundo
  (INV-002 §0 y §4).
- **Estilo de la interfaz:** se asumió el estilo de las herramientas ITSM (menú por perfil, tablas densas,
  estados como etiquetas con significado), con los valores de diseño de Carbon v11, que tiene licencia
  Apache 2.0. Los nombres de esas herramientas no aparecen en la interfaz (INV-004 §3).
- **Opcionales:** se asumió que el problema a resolver es el del contexto: nadie sabe cuántas solicitudes
  hay abiertas, cuánto demoran ni quién las tiene. Por eso se eligen dos opcionales que atacan directo esas
  preguntas: el **dashboard de métricas** (cuántas abiertas y cuánto demoran, con acceso a los tickets
  detrás de cada número) y la **reasignación** (quién tiene cada ticket, porque el responsable cambia con
  frecuencia). Se descartan los demás:

  | Opcional descartado | Por qué |
  |---|---|
  | SLA por prioridad | Hoy el problema es saber cuántas hay y cuánto demoran; fijar metas viene después de medir |
  | Comentarios en el ticket | El problema no es el historial de la conversación sino quién tiene el ticket; la reasignación aporta más |
  | Adjuntos | Mismo criterio que los comentarios |
  | Notificaciones | Cumplen una función posterior («avísame cuando cambie»); hoy falta un paso antes |
  | Búsqueda y filtros | El acceso desde el dashboard a los tickets cubre la necesidad de ver el detalle |
  | Categorización automática | Se necesitan datos antes de automatizar: el solicitante ya elige la categoría y hoy no se sabe cuántos tickets se clasifican mal. Hacerlo bien con IA exige además un set de evaluación y un plan de respaldo que no caben en el tiempo del ejercicio |
