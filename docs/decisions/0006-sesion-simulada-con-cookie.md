---
status: Aceptada
date: 2026-12-16
decision-makers: JP
---

# ADR-006 · La sesión simulada es una cookie `HttpOnly` con el id del usuario de ejemplo

Área: Arquitectura · Autor: JP (asistido por Claude Code:claude-opus-5-5) · Origen: diseño de `mvp01-ola1-entrar-y-crear-ticket` · decisión 1 · Registrada: 2026-12-16 19:55 (Chile) · Relacionadas: ADR-002, ADR-008, ADR-ST-011, ADR-ST-012, ADR-ST-015

## Contexto y problema

ADR-002 decide una autenticación simulada con «Entrar como», sin contraseña. Falta decidir cómo la API
sabe, en cada request de las seis olas, quién eligió la persona, y cómo la matriz de permisos inicia
sesión (`iniciar_sesion`, ADR-ST-011).

## Opciones consideradas

| Opción | Por qué se descartó |
|---|---|
| Encabezado `X-Usuario` guardado en `localStorage` | La skill `dev-frontend-react` prohíbe guardar la identidad en el storage del navegador, y cada request tendría que agregarlo a mano |
| Cookie firmada o JWT | ADR-002 acepta que cualquiera entre como cualquiera: firmar no protege nada y agrega un secreto que manejar |

## Resultado de la decisión

- `POST /api/sesion` con `{usuario_id}` valida que el usuario exista y responde con la cookie
  `sd_usuario=<id>`, `HttpOnly`, `SameSite=Strict`, `Path=/api`.
- `GET /api/sesion` devuelve el usuario actual, o 401 si no hay cookie o el id no existe.
- `DELETE /api/sesion` borra la cookie y no exige sesión.
- El módulo `identidad` resuelve la cookie contra la tabla `usuario` y publica `UsuarioActualDep` en su
  `__init__.py`; los otros módulos la importan por esa API pública. No vive en `plataforma`, porque
  `plataforma` no puede importar módulos (ADR-ST-012).
- `GET /api/usuarios-de-ejemplo`, `/api/livez` y `/api/readyz` no exigen sesión (ADR-ST-015).

### Consecuencias

- ✅ El front no guarda la identidad: el navegador envía la cookie solo a `/api`, y los scripts no la leen.
- ✅ La matriz de permisos inicia sesión con un `POST /api/sesion`.
- ⚠️ Cambiar el valor de la cookie basta para entrar como otro usuario. Es lo que ya acepta ADR-002.
- ⚠️ Reemplazarla por un login real cambia solo `identidad`, no las rutas que usan `UsuarioActualDep`.

### Reglas para agentes (confirmación)

- La identidad de la persona sale solo de `UsuarioActualDep`; ninguna ruta lee la cookie directamente.
- La cookie se emite con `HttpOnly`, `SameSite=Strict` y `Path=/api`. El front no la lee ni guarda la
  identidad en `localStorage` ni `sessionStorage`.
- No agregues firma, JWT, contraseñas ni proveedor de identidad sin un ADR que reemplace a este y a
  ADR-002.
- Toda ruta de tickets responde 401 sin sesión, y su caso está en `tests/seguridad/matriz-permisos.yaml`.
