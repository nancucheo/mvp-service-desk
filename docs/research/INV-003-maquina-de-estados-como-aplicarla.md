# INV-003 · Máquina de estados: cómo aplicarla (notas para después)

| | |
|---|---|
| **Fecha** | 2026-12-14 |
| **Origen** | Trabajo previo, hecho antes del reloj en un proyecto de ensayo anterior |
| **Estado** | Abierta: notas por aplicar, no decididas |
| **Hecha por** | JP, con análisis asistido por Claude (Anthropic) en una sesión de chat |
| **Pregunta** | ¿Cómo se lleva a la práctica la máquina de estados del ticket (validaciones, eventos, métricas)? |

La máquina de estados define **qué** estados y transiciones existen. Este documento junta el **cómo**, que se revisará y
decidirá más adelante (en DECISIONS.md o en el `design.md` del change correspondiente). Nada de lo que
sigue es una decisión todavía.

---

## 1. Ejemplo que recorre el flujo

María pide acceso al ERP; en soporte están Pedro y Ana.

| Acción | Ejemplo |
|---|---|
| Crear | María crea "Acceso al ERP" en la categoría *Acceso o cuenta* y completa la plantilla |
| Tomar | Pedro ve el ticket en la cola y lo toma |
| Reasignar | Pedro sale de vacaciones y se lo pasa a Ana; el ticket sigue "En progreso" |
| Soltar | Ana no tiene permisos de ERP y lo devuelve a la cola sin pasárselo a nadie |
| Resolver | Pedro: "Creé tu usuario en el ERP con perfil de consulta" |
| Confirmar | María entra al ERP, funciona y confirma |
| Rechazar | María: "Entro, pero no veo el módulo de facturas" → vuelve a Pedro |
| Cancelar | El ticket solo dice "no funciona": Pedro lo cancela con motivo "información insuficiente" y María crea uno nuevo |

## 2. Notas de implementación por evaluar

- **Dónde se validan las transiciones:** en el backend, en un solo módulo; la interfaz solo muestra las
  acciones permitidas. Cualquier transición fuera de la máquina de estados se rechaza.
- **Eventos:** cada acción inserta un evento en el log de eventos con quién, cuándo, estado anterior →
  nuevo, responsable anterior → nuevo, y la nota o el motivo. Soltar genera dos eventos (responsable y
  estado), o uno con ambos cambios: por decidir.
- **Responsable al cerrar o cancelar:** se conserva el último, para saber quién lo resolvió.
- **Métricas para el dashboard:**
  - "Abiertas" = Abierto + En progreso + Esperando confirmación.
  - "Tiempo de resolución" = de *Crear* a *Resolver*. El tiempo en "Esperando confirmación" es turno del
    solicitante y no cuenta contra el agente.
  - Posibles: tiempo hasta tomar, cantidad de rechazos, cantidad de reasignaciones.
- **Nombres visibles por perfil:** el solicitante podría ver nombres distintos a los del agente (como en
  JSM, INV-001 §1). Por ejemplo, "Esperando confirmación" → "Requiere tu confirmación".

## 3. Variantes abiertas

- Que el solicitante pueda cancelar su propio ticket mientras está "Abierto".
- Cierre automático de tickets que llevan N días en "Esperando confirmación" (Zendesk lo hace).
- Cancelado como resolución de Cerrado, en vez de estado propio (como Resolution en JSM).
