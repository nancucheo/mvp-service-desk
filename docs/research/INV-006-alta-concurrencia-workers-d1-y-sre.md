---
status: Completada
date: 2026-12-16
---

# INV-006 · ¿Qué prácticas de alta concurrencia y límites de Workers/D1 faltan evaluar para escalar el Service Desk?

Autor: JP (asistido por Antigravity:Gemini 4 Neon) · Pedida por: revisión técnica de `mvp01-ola1-entrar-y-crear-ticket` y secciones «Escala» y «Deuda técnica asumida» de `docs/DECISIONS.md`

## Pregunta

¿Qué límites técnicos reales tiene Cloudflare Workers + D1 y qué prácticas de ingeniería de alta concurrencia (Google SRE) faltan evaluar respecto al diseño actual de la v1, cuáles conviene adoptar ya y cuáles documentar como escala o deuda técnica?

## Punto de partida

La v1 está diseñada para ~1.100 tickets/mes (< 0,01 tickets/s en hora peak) y el escenario de escala del enunciado es de 50.000 tickets/mes (~0,2 tickets/s en peak, ~3,6M eventos/año) con 5 áreas de soporte ([INV-002](INV-002-volumen-y-peaks.md)). El starter ya cubre monolito modular, `batch()` atómico, RFC 9457, logs JSON con semconv OTel en lista blanca y healthchecks `/api/livez` y `/api/readyz`, pero faltaba contrastarlo contra prácticas de alta concurrencia y límites reales de D1.

## Fuentes

| # | Fuente | Tipo | Fecha |
|---|---|---|---|
| 1 | [Cloudflare D1 — Limits & Architecture](https://developers.cloudflare.com/d1/platform/limits/) | oficial | 2026-12-16 |
| 2 | [Cloudflare D1 — Read Replication & Sessions API](https://developers.cloudflare.com/d1/best-practices/read-replication/) | oficial | 2026-12-16 |
| 3 | [Google SRE Book — Monitoring Distributed Systems (Four Golden Signals)](https://sre.google/sre-book/monitoring-distributed-systems/) | oficial | 2026-12-16 |
| 4 | [Google SRE Book — Handling Overload](https://sre.google/sre-book/handling-overload/) | oficial | 2026-12-16 |
| 5 | [Google SRE Book — Addressing Cascading Failures](https://sre.google/sre-book/addressing-cascading-failures/) | oficial | 2026-12-16 |
| 6 | [INV-002 · Volumen y peaks de tickets](INV-002-volumen-y-peaks.md) | prueba propia / investigación previa | 2026-12-14 |

## Hallazgos

1. **D1 es *single-threaded* por instancia:** cada base D1 corre sobre un único Durable Object y ejecuta una consulta a la vez. El throughput máximo depende directamente de la duración de cada query ($\approx 1 / \text{latencia}$; ej. 10 ms $\rightarrow$ ~100 QPS, 100 ms $\rightarrow$ ~10 QPS). Si la cola de solicitudes se llena, D1 responde con error `overloaded` (1).
2. **Reducir round-trips y escalar lecturas en D1:** agrupar sentencias con `.batch()` amortiza el overhead por request (1). Para escalar lecturas, D1 ofrece *Read Replication* mediante la **Sessions API (`env.DB.withSession()`)**, que garantiza consistencia secuencial dentro de una sesión lógica; sin `withSession()`, todas las lecturas siguen yendo a la primaria. Para escalar escrituras o volumen, el patrón nativo de D1 es *scale-out* horizontal en múltiples bases (por tenant o área, hasta 10 GB cada una) (1, 2).
3. **Las lecturas analíticas compiten con la operación en D1:** a 50.000 tickets/mes, `evento_ticket` acumula ~3,6M de filas/año (6). Recorrerla en vivo para el dashboard bloquea el único hilo de D1 frente a la creación y transición de tickets (1, 6). Además, consultar `identidad` en un segundo round-trip por cada lectura de `tickets` (ADR-007) duplica viajes a D1 cuando hay muchas lecturas concurrentes.
4. **Idempotencia obligatoria bajo reintentos:** ante timeouts, *load shedding* o cortes de red, los clientes reintentan mutaciones. Sin claves de idempotencia (`Idempotency-Key`) deduplicadas en almacenamiento, un reintento de `POST /api/tickets` crea tickets duplicados (4, 5).
5. **Protección contra sobrecarga y *cascading failures*:** sin *rate limiting* por usuario/IP, límites de tamaño de payload (`max_body_size`) ni *load shedding* barato (`429`/`503`), los picos llenan colas, disparan latencia y provocan tormentas de reintentos. Del lado cliente se requieren *retry budgets* y backoff exponencial con *jitter* (4, 5).
6. **Observabilidad de las 4 Golden Signals y correlación end-to-end:** sin medir latencia (p50/p95/p99), tráfico, tasa de error y saturación no se pueden fijar SLOs ni *error budgets* (3). Correlacionar logs y respuestas exige un identificador transversal de request (`X-Request-Id` / `traceparent`) y el `usuario.id` en el contexto de error, no solo un `ocurrencia.id` generado cuando algo falla.
7. **Paginación *keyset* y caché de catálogos:** en listados con escrituras concurrentes, `OFFSET` escanea y descarta filas ($O(N)$) y puede duplicar o saltar registros; la práctica estándar es paginación por cursor estable (ej. `(creado_en, id)`) con `limit` acotado. Para catálogos casi estáticos (`categoria`, `usuario` de ejemplo), cachear en el cliente (`staleTime`) y/o borde (`Cache-Control` / `ETag`) reduce viajes innecesarios al hilo único de D1 (1, 6).
8. **Migraciones sin caída (*expand-and-contract*):** con despliegues graduales o tráfico continuo, los cambios de esquema deben separarse en expansión compatible y contracción posterior para no romper código en vuelo.

**No verificado:** latencia real de consultas de `evento_ticket` con 3,6M filas en D1 en producción, ni disponibilidad de `withSession()` en la versión exacta de `workers-py` instalada en este repo (se verificará solo si se aborda el escenario de escala).

## Decisiones que informa

| Pregunta de diseño | Resuelta en |
|---|---|
| ¿Qué mejoras de bajo costo adoptamos desde la ola 1 (correlación de requests, `usuario.id` en errores y caché de catálogos)? | [ADR-009](../decisions/0009-correlacion-de-requests-y-cache-de-catalogos.md) |
| ¿Qué se rompería o rediseñaría con 50.000 tickets/mes y 5 áreas de soporte? | [DECISIONS.md · Escala](../DECISIONS.md#escala-qué-se-rompería-o-rediseñaría-con-50000-ticketsmes-y-5-áreas-de-soporte) |
| ¿Qué prácticas de alta concurrencia se dejan fuera conscientemente en la v1? | [DECISIONS.md · Deuda técnica asumida](../DECISIONS.md#deuda-técnica-asumida) |
