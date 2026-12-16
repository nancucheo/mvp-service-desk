---
status: Aceptada
date: 2026-12-16
decision-makers: JP
---

# ADR-002 · La autenticación es simulada con «Entrar como» y hay dos perfiles: solicitante y agente

Área: Producto · Autor: JP (asistido por Claude Code:claude-opus-5-5) · Origen: MVP01 v1 · D-08 (Es / No es / Hace / No hace) y D-12 (Journeys) · Registrada: 2026-12-16 19:14 (Chile) · Relacionadas: ADR-003, ADR-005, ADR-ST-011

## Contexto y problema

El enunciado pide al menos dos perfiles con vistas distintas y permite simular la autenticación. Hay que
decidir cómo se entra al sistema y cuántos perfiles hay, considerando que la jefa de soporte (Patricia,
persona principal del MVP) necesita el dashboard.

## Opciones consideradas

| Opción | Por qué se descartó |
|---|---|
| Login real | No se discutió: el enunciado permite simular la autenticación |
| Tercer perfil de jefatura de soporte, que mira el dashboard (MVP01 v1 · D-07, reemplazada por D-12) | JP la reemplazó por dos perfiles con la jefa como agente (razón no indicada) |

## Resultado de la decisión

- Una pantalla «Entrar como» lista usuarios de ejemplo de CoFake de cada perfil, sin contraseña. El
  perfil del usuario elegido define su vista y sus permisos.
- El sistema tiene dos perfiles: **solicitante** y **agente**. Patricia, la jefa de soporte, es una
  persona con perfil de agente; el dashboard está en la vista de agente.

### Consecuencias

- ✅ Cumple el mínimo de dos perfiles sin una vista ni permisos extra para la jefatura.
- ⚠️ Cualquiera que abra la aplicación puede entrar como cualquier usuario: la autenticación no protege
  nada.
- ⚠️ Todo agente ve el dashboard y puede actuar sobre cualquier ticket no final (ADR-003).

### Reglas para agentes (confirmación)

- No implementes contraseñas, tokens de proveedor de identidad ni un tercer perfil.
- El perfil del usuario es `solicitante` o `agente`; las vistas y los permisos dependen solo de él.
- El dashboard solo es accesible para el perfil agente.
- Cada regla de permisos por perfil tiene su fila en `tests/seguridad/matriz-permisos.yaml` (ADR-ST-011).
