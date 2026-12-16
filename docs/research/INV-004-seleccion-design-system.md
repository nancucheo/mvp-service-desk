# INV-004 · Selección del design system: estilo tipo Jira con licencia compatible

| | |
|---|---|
| **Fecha** | 2026-12-14 |
| **Origen** | Trabajo previo, hecho antes del reloj en un proyecto de ensayo anterior |
| **Estado** | Completada |
| **Hecha por** | JP, con investigación asistida por Claude (Anthropic) en una sesión de Claude Code |
| **Pregunta** | ¿De qué sistema de diseño se toman el estilo y los patrones del Service Desk para no inventarlos, con una licencia que permita usarlo en un repositorio público? |
| **Fuera de alcance** | Elegir una librería de componentes o un framework de interfaz (depende del stack, aún no decidido) |

Este documento registra **hallazgos**, no decisiones. La decisión se registra en `../DECISIONS.md`
y el resultado vive en `../DESIGN-SYSTEM.md`.

---

## 0. Punto de partida

El primer prototipo del MVP01 (J-03, dashboard de Patricia) usó un estilo propio. Al revisarlo, JP vio que
se veía improvisado y pidió partir de un estilo conocido, "tipo Jira", para no reinventar la rueda.
Problemas observados en la captura del 14 dic 2026:

| Problema | Causa |
|---|---|
| Números desalineados en la tabla "Quién los tiene" | Los ceros eran texto y los demás eran botones con relleno |
| Tabla ruidosa | Todos los números enlazados iban subrayados |
| Mucho espacio en blanco, poca densidad | Tarjetas con bordes y márgenes amplios, sin una escala de espaciado |
| Franja superior cortada en anchos medianos | Sin reglas de layout |

## 1. Opciones evaluadas

### 1.1 Atlassian Design System (el de Jira)

Fuente: [atlassian.design/license](https://atlassian.design/license), última actualización 2025-03-13.

- Otorga una licencia *"limited, worldwide, royalty-free, non-assignable, non-sublicensable, and
  non-exclusive"* para usar el sistema *"in connection with creating, testing, otherwise using, and
  distributing plugins, extensions, add-ons or other software products or services that interoperate or
  are integrated with Atlassian's software and cloud products and apps"*.
- Prohíbe modificarlo o adaptarlo, crear obras derivadas y distribuirlo a terceros.
- Atlassian *"reserves all rights not expressly granted to you"*.

**Hallazgo:** el Service Desk no interopera ni se integra con productos de Atlassian, así que queda fuera
de la concesión. Un `design.md` "estilo Jira" con sus valores sería una obra derivada. Es lectura del
texto de la licencia, no un análisis legal.

Sí sirven sus **patrones**, que no son de nadie. Su componente Lozenge
([atlassian.design/components/lozenge/examples](https://atlassian.design/components/lozenge/examples))
documenta una semántica de estados que coincide con la práctica común: `neutral` (por defecto),
`information` (en progreso), `warning` (pendiente, requiere atención), `success` (resuelto), `danger`
(fallido, bloqueado), `discovery` (nuevo).

No se pudieron leer los valores de color ni la tipografía: las páginas de paleta y de tokens cargaron
vacías (se renderizan con JavaScript). No hacen falta, porque la opción se descarta por licencia.

### 1.2 IBM Carbon Design System

| Qué | Hallazgo | Fuente |
|---|---|---|
| Licencia | Apache 2.0, copyright 2015 IBM Corp. | [LICENSE](https://raw.githubusercontent.com/carbon-design-system/carbon/main/LICENSE) |
| Marcas | La sección 6 de la licencia no concede el uso de los nombres comerciales ni marcas del licenciante, salvo para describir el origen | Misma fuente |
| Tipografía | IBM Plex Sans, licencia OFL-1.1 | [github.com/IBM/plex](https://github.com/IBM/plex) |
| Orientación | Herramientas internas empresariales: tablas de datos densas, tags de estado, dashboards | [carbondesignsystem.com](https://carbondesignsystem.com) |

**Valores verificados** (documentación v11, tema White, salvo indicación):

| Grupo | Valores | Fuente |
|---|---|---|
| Superficies y bordes | background #ffffff (White) / #f4f4f4 (Gray 10); layer-01 #f4f4f4 (White) / #ffffff (Gray 10); layer-hover-01 #e8e8e8; border-subtle-01 #c6c6c6; border-strong-01 #8d8d8d | [color tokens](https://carbondesignsystem.com/building-blocks/foundations/color/tokens/); código `packages/themes/src/v10/white.ts` y `g10.ts` |
| Texto | text-primary #161616; text-secondary #525252; text-helper #6f6f6f; text-on-color #ffffff | Mismas fuentes |
| Interacción | interactive, link-primary, button-primary y focus #0f62fe; button-primary-hover #0050e6; button-secondary #393939 | Mismas fuentes |
| Soporte | error #da1e28; success #24a148; warning #f1c21b; info #0043ce | Mismas fuentes |
| Tags (fondo / texto) | gray #e0e0e0 / #161616; cool-gray #dde1e6 / #121619; blue #d0e2ff / #0043ce; green #a7f0ba / #0e6027; red #ffd7d9 / #a2191f; purple #e8daff / #6929c4; warm-gray #e5e0df / #171414; magenta #ffd6e8 / #9f1853; teal #9ef0f0 / #005d5d | [tag style](https://carbondesignsystem.com/building-blocks/core/components/tag/style/) |
| Espaciado | 2, 4, 8, 12, 16, 24, 32, 40, 48, 64, 80, 96, 160 px ($spacing-01 a $spacing-13) | [spacing](https://carbondesignsystem.com/elements/spacing/overview/) |
| Tipografía | body-01 14/20 400; body-compact-01 14/18 400; heading-01 14/20 600; heading-03 20/28 400; heading-04 28/36 400; heading-05 32/40 400 | [type sets](https://carbondesignsystem.com/building-blocks/foundations/typography/type-sets/) |
| Filas de tabla | xs 24, sm 32, md 40, lg 48, xl 64 px | [data table style](https://carbondesignsystem.com/components/data-table/style/) |

**Discrepancias código v10 vs documentación v11** (se tomó la documentación):

| Token | Código v10 | Documentación v11 |
|---|---|---|
| layer-hover-01 | #e5e5e5 | #e8e8e8 |
| button-primary-hover | #0353e9 | #0050e6 |
| support-success | #198038 (green 60) | #24a148 (green 50) |
| border-subtle-01 | #e0e0e0 (gray 20) | #c6c6c6 (gray 30) |

**No verificado:** el estilo de texto label-01 (12/16) y los fondos de las notificaciones en línea
(#defbe6, #fff1f1, #edf5ff). Quedan marcados "a verificar" en `DESIGN-SYSTEM.md`.

### 1.3 GitHub Primer

Se consideró por sobrio y conocido, y por sus etiquetas de estado de issues y pull requests, que calzan con
tickets. Su licencia (MIT, según se informa comúnmente) **no se verificó en la fuente** en esta
investigación, porque Carbon quedó elegido antes.

### 1.4 Valores propios con patrones ITSM

Sin riesgo de licencia, pero vuelve a inventar la paleta y la escala, que fue lo que falló en el primer
prototipo.

## 2. Comparación

| Criterio | Atlassian (Jira) | Carbon | Primer | Propio |
|---|---|---|---|---|
| Licencia compatible con un repo público no integrado | ❌ | ✅ Apache 2.0 | ⚠️ no verificada | ✅ |
| Orientado a herramientas internas con tablas densas | ✅ | ✅ | ⚠️ | — |
| Valores verificados en la fuente | ❌ no cargaron | ✅ | ❌ | — |
| Evita reinventar | ✅ | ✅ | ✅ | ❌ |

## 3. Resultado

1. El estilo "tipo Jira" se obtiene de los **patrones** de las herramientas ITSM (menú por perfil, tablas
   densas, estados como etiquetas con significado), no de los assets de Atlassian.
2. Los **valores** se toman de Carbon v11 (Apache 2.0), con el tema Gray 10 para la app.
3. Los nombres "IBM", "Carbon", "Jira" y "Atlassian" no aparecen en la interfaz; solo se atribuyen en
   `DESIGN-SYSTEM.md`.
4. Los estados del ticket se mapean a tags de Carbon siguiendo la semántica de estados: Abierto gray, En
   progreso blue, Esperando confirmación purple, Cerrado green, Cancelado red.
5. Con el design system aplicado, el prototipo J-03 se rehízo y quedó aprobado por JP ("está perfecto",
   14 dic 2026), incluido el selector de período que se agregó después.

**Decisiones que informa:** el design system de la interfaz y el componente "Selector de período" de `DESIGN-SYSTEM.md`.
