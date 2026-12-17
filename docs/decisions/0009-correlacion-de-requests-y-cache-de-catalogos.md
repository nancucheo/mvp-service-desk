---
status: Aceptada
date: 2026-12-16
decision-makers: JP
---

# ADR-009 · Correlación de requests (`X-Request-Id` y `usuario.id`) y caché de catálogos en el front

Área: Arquitectura · Autor: JP (asistido por Antigravity:Gemini 4 Neon) · Origen: revisión de `mvp01-ola1-entrar-y-crear-ticket` · Registrada: 2026-12-16 22:56 (Chile) · Se basa en: [INV-006 §6 y §7](../research/INV-006-alta-concurrencia-workers-d1-y-sre.md) · Relacionadas: ADR-006, ADR-ST-010, ADR-ST-012, ADR-ST-016

## Contexto y problema

El starter (`ADR-ST-010`) ya incluye `usuario.id` en la lista blanca de `plataforma/registro.py`, pero `_contexto()` en `plataforma/errores.py` no lo rellena porque el starter no tenía sesión. Además, `ocurrencia.id` solo se crea cuando ocurre un error: no existe un identificador transversal de request para correlacionar cliente, respuesta y logs. Por último, en el front los catálogos de la v1 (`categorias` y `usuarios-de-ejemplo`) se siembran en la migración y no cambian, por lo que volver a consultarlos en cada foco de ventana genera viajes innecesarios a D1.

## Opciones consideradas

| Opción | Por qué se descartó |
|---|---|
| Mantener solo `ocurrencia.id` en errores y sin `usuario.id` | Dificulta correlacionar un reporte de usuario con el flujo completo del request y deja sin usar el campo `usuario.id` que ya prevé ADR-ST-010 |
| Implementar trazabilidad distribuida completa (W3C `traceparent` + logging de todos los requests con latencia + OTLP) | Excede el alcance y tiempo de la v1 (~1.100 tickets/mes); queda documentado como deuda técnica en `DECISIONS.md` |
| Cachear catálogos en `localStorage` o en Cloudflare Cache API desde la ola 1 | Suma complejidad de invalidación innecesaria para la v1; `staleTime` en TanStack Query resuelve el 90% del problema sin nueva infraestructura |

## Resultado de la decisión

1. **`usuario.id` en contexto de error:** `UsuarioActualDep` (módulo `identidad`, ADR-006) guarda `request.state.usuario_id = usuario.id` al resolver la sesión. `_contexto()` en `plataforma/errores.py` lee `getattr(request.state, "usuario_id", None)` y, si existe, lo pasa como `usuario__id` a `registrar()`. Así `plataforma` sigue sin importar `identidad` (ADR-ST-012).
2. **`request.id` transversal (`X-Request-Id`):** un middleware en `plataforma/` toma `X-Request-Id` entrante si viene con formato seguro (ASCII alfanumérico/`-`/`_`, máx. 64 caracteres) o genera un UUID hex nuevo, lo guarda en `request.state.request_id`, lo devuelve en el encabezado de respuesta `X-Request-Id` y lo incluye en `_contexto()` como `request__id`. Se agrega `"request.id"` a `CAMPOS_PERMITIDOS` de `plataforma/registro.py` (ampliando la lista blanca del producto sin contradecir ADR-ST-010).
3. **Caché de catálogos en el front:** las queries de TanStack Query para `GET /api/categorias` y `GET /api/usuarios-de-ejemplo` configuran `staleTime: 5 * 60 * 1000` (5 minutos), evitando reconsultas repetidas a D1 mientras el usuario navega.

### Consecuencias

- ✅ Cada respuesta de `/api/*` y cada log de error comparten `request.id` (y `usuario.id` cuando hay sesión), sin acoplar `plataforma` a `identidad`.
- ✅ Se reducen consultas repetitivas a D1 en los catálogos estáticos de la v1 con una sola línea por query.
- ⚠️ No reemplaza el logging de latencia por request (Golden Signals) ni trazabilidad W3C completa, que quedan registrados como deuda técnica para escala.

### Reglas para agentes (confirmación)

- Toda respuesta de `/api/*` incluye el encabezado `X-Request-Id` y todo log emitido desde `plataforma/errores.py` incluye `request.id` (y `usuario.id` si `request.state.usuario_id` está definido).
- `UsuarioActualDep` asigna `request.state.usuario_id` al autenticar; `plataforma/` nunca importa `modulos.identidad`.
- Las queries de TanStack Query de catálogos sembrados (`usuarios-de-ejemplo` y `categorias`) declaran `staleTime` de 5 minutos (`5 * 60 * 1000`).
