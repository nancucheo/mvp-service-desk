# INV-002 · Volumen y peaks de tickets: carga de la v1 y escenario de 50.000/mes

| | |
|---|---|
| **Fecha** | 2026-12-14 |
| **Origen** | Trabajo previo, hecho antes del reloj en un proyecto de ensayo anterior |
| **Estado** | Completada |
| **Hecha por** | JP, con investigación asistida por Claude (Anthropic) en una sesión de chat |
| **Pregunta** | ¿Qué carga tendrá la v1 para una organización de ~800 personas, y qué significa en números el escenario de 50.000 tickets/mes que pide el enunciado? |
| **Fuera de alcance** | Dotación de agentes; costo por ticket |

Este documento registra **hallazgos y cálculos**, no decisiones. Las cifras de trabajo que se adopten se
registran en `../DECISIONS.md` y citan este ID.

---

## 0. Punto de partida: los supuestos iniciales de JP

Antes de investigar, JP partió de estos supuestos (14 dic 2026):

| Supuesto inicial | Cálculo |
|---|---|
| El enunciado no da volumen actual, pero sí el escenario de escala: 50.000 tickets/mes | ~600.000 al año |
| 21 días hábiles al mes | 2.380 tickets por día hábil |
| Jornada hábil de 9 horas | 264 tickets por hora hábil |
| | 4,4 tickets por minuto hábil |
| Por lo general ~80% de los tickets entra en horario hábil, aunque depende mucho del ICP | — |
| Hace falta una regla general para estimar los peaks | — |

**Qué ajustó la investigación:**

| Supuesto inicial | Qué se encontró | Ajuste |
|---|---|---|
| 80% en horario hábil | El cálculo de 2.380/día usaba el 100%, no el 80%. En TI interna con trabajo híbrido llega ~53% en horario hábil (Freshworks); en B2B a clientes, 75–82% (fuente secundaria) | Rango de 55% a 80%: 1.310 – 1.905 tickets por día hábil a 50.000/mes |
| 50.000/mes como volumen de la organización | 800 personas generan ~330 – 1.100 tickets/mes según benchmarks | 50.000/mes es un escenario de escala (45 a 150 veces la carga actual); la v1 se diseña para 1.100/mes |
| Regla general para peaks | Razón peak/media por día (martes ≈ 1,175) y por hora (2,0 – 2,8) | Hora peak a 50.000/mes: 342 – 696 tickets (~0,2 por segundo) |
| Que depende del ICP | Se confirma: el ICP aquí es el empleado interno, con trabajo híbrido | Se usa el rango, no un valor único |

## 1. Demanda por persona (benchmarks)

| Fuente | Dato | Para 800 personas |
|---|---|---|
| HDI / MetricNet (2018) | Entre 0,54 tickets por puesto al mes (manufactura de equipos) y 1,38 (alta tecnología) | 432 – 1.104 tickets/mes |
| Umbrex | Muchas empresas observan 5 a 10 tickets de TI por empleado al año | 333 – 667 tickets/mes |

**Rango de carga actual estimada: ~330 a ~1.100 tickets/mes.** El escenario de 50.000/mes es entre 45 y
150 veces eso: no es la carga de esta organización hoy, sino un escenario de crecimiento (más áreas, más
usuarios o ambos).

## 2. Distribución en el tiempo

| Fuente | Hallazgo | Calidad |
|---|---|---|
| Freshworks (abr 2026), millones de interacciones de Freshservice entre sep 2025 y mar 2026 | 47% de los tickets de TI interna llegan fuera del horario laboral estándar (no lo define). Fin de semana ≈ 35% de un día hábil. Alza de ~20% al cierre de trimestre | Alta (datos propios del proveedor) |
| HubSpot 2025, citado por un agregador | En B2B empresarial, el volumen fuera de horario es 18–25% | Baja (fuente secundaria) |
| Jitbit, 7 millones de tickets | La franja de 9 a 12 es la de más carga en todos los help desks analizados. Martes a jueves son los días más cargados; viernes cae | Media |
| Sunrise Software, encuesta a 130 gerentes de TI (antigua) | 62,1% de las consultas llegan entre las 8 y las 10 de la mañana, sobre todo los lunes | Baja (antigua, extrema) |
| Fixify (2026) | El martes concentró el 23,5% del volumen semanal de su muestra | Media |
| Robust Perception | La razón peak/media es la herramienta principal para convertir volumen diario o mensual en carga por segundo | Regla general |
| Caso B2B (AAXIS) | Razón peak/media ≈ 1,35, típica de rango medio en B2B | Un caso |

**Conclusión:** el supuesto inicial de "80% en horario hábil" es razonable para soporte B2B a clientes,
pero no está garantizado para TI interna con trabajo híbrido (Freshworks: ~53%). Se trabaja con un
**rango de 55% a 80% en horario hábil**.

## 3. Supuestos de cálculo

- 21 días hábiles al mes; jornada de 9 horas.
- Factor día: 1,175 (martes = 23,5% de la semana frente a 20% de un día promedio).
- Factor hora: 2,0 a 2,8 respecto de la hora promedio. El 2,8 sale de la encuesta de Sunrise (31% del día en
  una hora frente a 11% promedio); el 2,0 es un supuesto conservador, no un dato.
- ~6 eventos por ticket (creado, asignado, en progreso, resuelto, confirmado/cerrado y una reasignación
  ocasional).

## 4. Cifras

| | **v1 (carga de diseño)** | **Escenario de escala** |
|---|---|---|
| Tickets/mes | **1.100** (techo del rango actual) | **50.000** |
| Tickets/año | 13.200 | 600.000 |
| Por día hábil, si todo llegara en horario hábil | 52 | 2.381 |
| Por día hábil, 55%–80% en horario hábil | 29 – 42 | 1.310 – 1.905 |
| Hora promedio hábil | 3 – 5 | 146 – 212 |
| **Hora peak** | **8 – 15** | **342 – 696** |
| Por minuto en la hora peak | < 1 | 6 – 12 |
| Por segundo en la hora peak | < 0,01 | ~0,2 |
| Eventos/mes | 6.600 | 300.000 |
| Eventos/año | ~79.000 | ~3.600.000 |

## 5. Hallazgos

1. **La escritura no es el problema en ningún escenario:** ~0,2 tickets/s en el peak a 50.000/mes es
   trivial para cualquier base de datos relacional, incluso multiplicado por 10.
2. **El punto débil a escala son las lecturas:** el log de eventos acumula ~3,6 millones de filas al año, y
   un dashboard que lo recorre en cada visita compite con la operación.
3. **El horario importa para la operación, no para la infraestructura:** con 20–45% de tickets fuera de
   horario, la cola de la mañana siguiente concentra trabajo (relevante para la escala a 5 áreas y para un
   futuro SLA).
4. **Para la v1, la carga de diseño (1.100/mes) permite soluciones simples** (OFFSET, métricas en vivo)
   sin riesgo.

## 6. No verificado

- La definición de "horario laboral estándar" que usa Freshworks.
- El factor hora 2,0 (supuesto). El 2,8 viene de una encuesta antigua.
- Ningún dato es de Chile ni de la industria farmacéutica.

## 7. Fuentes (consultadas el 2026-12-14)

- HDI / MetricNet, tickets por usuario al mes: https://www.thinkhdi.com/library/supportworld/2018/metric-of-month-tickets-per-user-per-month
- Umbrex, tickets de TI por empleado: https://umbrex.com/resources/company-analysis/information-technology/it-tickets-per-employee/
- Freshworks, "ghost shift" (47% fuera de horario): https://www.freshworks.com/theworks/employee-experience/ghost-shift-workers
- Cobertura de la nota de Freshworks: https://securitybrief.co.uk/story/freshworks-data-shows-after-hours-it-support-gap-widens
- Agregador citando HubSpot 2025 (B2B 18–25% fuera de horario): https://stealthagents.com/research/customer-support-after-hours-statistics-2026/
- Jitbit, análisis de 7 millones de tickets: https://www.jitbit.com/news/255-lessons-learned-from-analyzing-7-million-customer-support-tickets/
- Sunrise Software vía ITPro, peak del lunes: https://www.itpro.com/uk/605184/it-requests-cause-monday-morning-blues
- Fixify vía Cygnet (martes 23,5%): https://www.cygnet.one/blog/it-service-demand-forecasting-around-business-peaks-and-releases/
- Robust Perception, razón peak/media: https://robustperception.io/do-you-know-your-peak-to-mean-ratio
- Caso B2B (peak/media 1,35): https://medium.com/geekculture/estimating-peak-web-traffic-for-e-commerce-websites-25b7368c2051
