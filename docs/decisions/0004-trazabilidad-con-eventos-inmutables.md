---
status: Aceptada
date: 2026-12-16
decision-makers: JP
---

# ADR-004 · La trazabilidad es un evento inmutable por acción, y el solicitante ve el historial de su ticket

Área: Producto · Autor: JP (asistido por Claude Code:claude-opus-5-5) · Origen: MVP01 v1 · D-16 (Journeys) · Registrada: 2026-12-16 19:14 (Chile) · Se basa en: [INV-003 §2](../research/INV-003-maquina-de-estados-como-aplicarla.md) · Relacionadas: ADR-003, ADR-005, ADR-ST-011, ADR-ST-014

## Contexto y problema

El enunciado pide trazabilidad: saber qué pasó con un ticket y cuándo. Hoy el solicitante no sabe qué pasó
con su pedido ni quién lo tiene. Hay que decidir qué se registra y quién lo ve.

## Opciones consideradas

| Opción | Por qué se descartó |
|---|---|
| Que el solicitante vea solo el estado y el responsable | No se discutió en detalle; JP eligió el historial completo porque es justo lo que hoy no sabe |

## Resultado de la decisión

Cada acción de la máquina de estados (ADR-003) deja un evento inmutable con quién, cuándo, la acción, el
estado anterior y el nuevo, el responsable anterior y el nuevo, y la nota o el motivo. El detalle del
ticket muestra el historial en orden. El solicitante ve el historial completo de su ticket, en solo
lectura.

### Consecuencias

- ✅ El historial responde qué pasó, quién lo tiene y cuándo, para el agente y para el solicitante.
- ✅ Las métricas del dashboard se calculan desde los eventos (ADR-005).
- ⚠️ Los eventos crecen con cada acción y no se borran.

### Reglas para agentes (confirmación)

- Toda acción de ADR-003 inserta su evento; resolver por otro agente inserta dos (reasignación y
  resolución).
- Los eventos no se actualizan ni se borran: no hay rutas ni métodos de repositorio para eso.
- El evento guarda actor, hora, acción, estado anterior y nuevo, responsable anterior y nuevo, y nota o
  motivo.
- La hora del evento sale del reloj inyectado y se expone en ISO 8601 UTC con «Z» (ADR-ST-011,
  ADR-ST-014).
- Un solicitante solo lee el historial de los tickets que creó.
