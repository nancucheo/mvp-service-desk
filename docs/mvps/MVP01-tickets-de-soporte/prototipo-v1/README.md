# Prototipo v1 · MVP01 · Tickets de soporte

## Ficha

| Campo | Valor |
|---|---|
| Origen | `docs/mvps/MVP01-tickets-de-soporte/MVP01-tickets-de-soporte-v1.md` (MVP01 · v1 · Cerrado) |
| Fidelidad | Baja (HTML navegable simple, sin pulir; patrones ITSM + valores base de Carbon v11) |
| Soporte | Aplicación web de escritorio |
| Fecha | 2026-12-16 |
| Estado | Cerrado |

## Avance

| Campo | Valor |
|---|---|
| Paso actual | 4. Guion de prueba y cierre |
| Situación | Completo |
| Pregunta pendiente | — |
| Última actualización | 2026-12-16 19:21 |

- [x] 1. Plan del prototipo
- [x] 2. Primer journey: J-05 (Patricia) — `j05-saber-como-esta-el-soporte.html`
- [x] 3. Resto de journeys: J-04 (Pedro) — `j04-atender-la-cola.html`; J-01 (María) — `j01-conseguir-un-acceso.html`; portada `index.html` *(J-03 omitido; J-02 diferido por tiempo, «Rechazar con motivo» accesible en J-01)*
- [x] 4. Guion de prueba y cierre

## Reglas de estilo del prototipo

Basadas en `docs/research/INV-004-seleccion-design-system.md` §3 (no reemplaza `docs/DESIGN-SYSTEM.md`):

- **Patrones ITSM:** barra superior con menú por perfil (solicitante: «Crear ticket», «Mis tickets»; agente: «Dashboard», «Cola»), tablas densas (filas de 40 px, números alineados a la derecha sin subrayado ruidoso), estados como etiquetas con significado.
- **Valores base (tema Gray 10):** fondo `#f4f4f4`, superficie `#ffffff`, hover `#e8e8e8`, borde sutil `#c6c6c6`, borde fuerte `#8d8d8d`; texto primario `#161616`, secundario `#525252`, ayuda `#6f6f6f`; acción/enlace/foco `#0f62fe` (hover `#0050e6`), botón secundario `#393939`, error `#da1e28`, éxito `#24a148`.
- **Etiquetas de estado (fondo / texto):**
  - `Abierto`: `#e0e0e0` / `#161616`
  - `En progreso`: `#d0e2ff` / `#0043ce`
  - `Esperando confirmación`: `#e8daff` / `#6929c4`
  - `Cerrado`: `#a7f0ba` / `#0e6027`
  - `Cancelado`: `#ffd7d9` / `#a2191f`
- **Restricciones:** sin nombres de terceros en la interfaz; datos ficticios de **CoFake** marcados como ejemplo; tipografía del sistema; sin selector de período ni filtros (`D-05`).

## Plan (aprobado)

Soporte: **aplicación web de escritorio** (HTML autónomo por journey, sin dependencias externas). «Entrar como» (`F-01`) vive en la portada (`index.html`) y como selector rápido en la barra superior de cada journey. Dashboard sin selector de período (fuera de MVP01 v1, `D-05`).

| Prioridad | Journey | Pasos con contacto | Pantallas | Features |
|---|---|---|---|---|
| 1 | J-05 · Patricia (P-03) · Saber cómo está el soporte | 1 (entrar), 2–3 (**dolor**: abiertas/tomadas/sin tomar y demora), 4 (lista detrás del número), 5 (detalle e historial), 6 (reasignar / redistribuir) | 1. Dashboard de soporte<br>2. Lista de tickets del indicador<br>3. Detalle e historial + reasignar / cambiar estado<br>4. Cola de tickets (desde el menú) | F-01, F-12, F-13, F-14, F-04, F-11, F-06 |
| 2 | J-04 · Pedro (P-02) · Atender la cola | 1 (cola), 2 (abrir y tomar), 3 (ver propios en cola), 5 (resolver con nota), 6 (reasignar, soltar, cancelar) | 1. Cola de todos los tickets (ordenada por estado y antigüedad)<br>2. Detalle del ticket: Tomar / Resolver con nota / Reasignar / Soltar / Cancelar | F-01, F-06, F-04, F-07, F-09, F-10, F-11 |
| 3 | J-01 · María (P-01) · Conseguir un acceso | 2 (entrar), 3–4 (categoría + plantilla + crear), 5 (Mis tickets), 6 y 8 (detalle, nota y confirmar) | 1. Crear ticket (categoría precarga plantilla y deriva tipo ITIL)<br>2. Mis tickets (estado y responsable)<br>3. Detalle del ticket (historial solo lectura + Confirmar / Rechazar) | F-01, F-02, F-03, F-04, F-05 |
| Diferido | J-02 · Jorge (P-04) · Que le arreglen una falla | 2, 3–4, 6 (rechazar con motivo), 7 | No se construyó archivo aparte por tiempo; «Falla de equipo» y «Rechazar con motivo» se prueban cambiando a Jorge en J-01 | F-02, F-03, F-04, F-05 |
| Omitido | J-03 · Camila (P-05) · Resolver una duda | 1–3 | Omitido: mismo flujo y pantallas que J-01 (solo cambia categoría a «Consulta») | — |

## Mapa

| Archivo | Pantalla | Journey y paso | Features | Hipótesis / objetivo que ayuda a probar |
|---|---|---|---|---|
| `index.html` | Portada · Entrar como | J-01 · 2; J-04 · 1; J-05 · 1 | F-01 | Separación clara de perfiles (solicitante vs agente, `D-08`, `D-12`) |
| `j05-saber-como-esta-el-soporte.html` | Dashboard de soporte | J-05 · 2–3 (**dolor**) | F-12, F-13 | O-01 (cuántas abiertas y tomadas sin planilla), O-02 (quién las tiene), O-04 (cuánto demoran: mediana y promedio) |
| `j05-saber-como-esta-el-soporte.html` | Lista de tickets del indicador | J-05 · 4 | F-14 | O-01 (llegar a los tickets detrás de cada número sin filtros, `D-05`) |
| `j05-saber-como-esta-el-soporte.html` | Detalle, historial y reasignar | J-05 · 5–6 | F-04, F-11, F-07, F-09, F-10 | O-03 (reconstruir historia completa), O-02 (redistribuir carga reasignando) |
| `j05-saber-como-esta-el-soporte.html` | Cola de tickets (desde menú) | J-05 · 6 | F-06 | O-02 (ver responsables en una sola cola, `D-18`) |
| `j04-atender-la-cola.html` | Cola de tickets | J-04 · 1 y 3 | F-06 | O-01, O-02 (una sola cola ordenada por estado y antigüedad cubre «mis tickets» sin vista aparte, `D-18`, `D-19`) |
| `j04-atender-la-cola.html` | Detalle y acciones de agente | J-04 · 2, 5 y 6 | F-04, F-07, F-09, F-10, F-11 | O-02 (tomar, reasignar, soltar), O-03 (eventos inmutables; dos eventos si resuelve otro agente, `D-13`), O-04 (resolver con nota) |
| `j01-conseguir-un-acceso.html` | Crear ticket | J-01 · 3–4 | F-02 | O-01 (categoría en lenguaje del solicitante precarga plantilla y deriva tipo ITIL sin campos obligatorios) |
| `j01-conseguir-un-acceso.html` | Mis tickets | J-01 · 5 | F-03 | O-02 (el solicitante ve estado y responsable sin preguntar por correo) |
| `j01-conseguir-un-acceso.html` | Detalle del ticket (solicitante) | J-01 · 6 y 8 (y J-02 · 6) | F-04, F-05 | O-03 (historial completo en solo lectura para el solicitante, `D-16`), O-04 (confirmar cierra el ticket; rechazar con motivo devuelve a En progreso) |

## Guion de prueba

### 1. J-05 · Patricia (jefa de soporte) — `j05-saber-como-esta-el-soporte.html`
- **Tarea:** «Acabas de entrar al Service Desk. Dime cuántos tickets hay abiertos ahora, quién tiene más carga, cuántos están sin tomar y cuánto demoran en cerrarse. Luego entra a los tickets de Pedro, revisa qué pasó con uno en progreso y pásaselo a Ana.»
- **Qué observar:** si distingue sin dudar «Abierto» (estado) de «Sin tomar» (sin responsable); si entiende la diferencia entre mediana y promedio de demora; si descubre que los números son clicables sin subrayado; si entiende el historial y verifica que el dashboard se actualizó tras reasignar.
- **Éxito (O-01 a O-04):** responde las cuatro preguntas desde el dashboard en menos de un minuto sin pedir una planilla, reconstruye la historia de un ticket y reasigna sin ayuda.

### 2. J-04 · Pedro (agente de soporte) — `j04-atender-la-cola.html`
- **Tarea:** «Entra a la cola, identifica el ticket sin asignar más antiguo, tómalo y verifica en la cola que quedó a tu nombre. Luego toma uno que ya esté en progreso y resuélvelo con una nota, o pásaselo a Ana.»
- **Qué observar:** si encuentra rápido sus propios tickets en la cola única sin filtros ni vista «Mis tickets asignados» (`D-18`, `D-19`); si entiende la diferencia entre «Soltar» y «Reasignar» (`D-15`); si nota que «Resolver» exige nota y deja el ticket en «Esperando confirmación» (no «Cerrado»).
- **Éxito (O-02, O-03):** toma y resuelve un ticket sin confundir estados, y el historial refleja cada transición con responsable y nota.

### 3. J-01 · María (solicitante) — `j01-conseguir-un-acceso.html`
- **Tarea:** «Pide un acceso a un sistema nuevo usando el formulario. Luego ve a "Mis tickets", revisa quién tiene tus solicitudes y confirma la que ya está lista para ti.»
- **Qué observar:** si elige la categoría correcta sin saber qué es ITIL; si aprovecha la plantilla precargada o la borra; si entiende que el historial es solo lectura y que no hay caja de comentarios (`D-02`); si encuentra la nota de resolución antes de confirmar (o rechazar con motivo).
- **Éxito (O-01, O-02, O-03):** crea el ticket con la plantilla sin ayuda, identifica quién atiende su ticket en progreso y confirma el resuelto dejándolo «Cerrado».

## Aprendizajes

- **Candidato (por confirmar al recorrer el prototipo):** ¿Patricia necesita ver la demora por período (por ejemplo, los últimos 7 o 30 días) para saber si mejora? *(Si se confirma, va a una v2 del MVP o a la deuda; afecta `D-05` / `F-13`).*
- **Límites de lo que prueba este prototipo (no cambian el MVP, tener en cuenta al medir):**
  - No prueba la **adopción** frente a correo y planillas (`D-10`, se mide fuera del producto).
  - Con 14 tickets de ejemplo no prueba la legibilidad de la cola única sin búsqueda ni filtros (`D-05`, `D-18`) al volumen real de ~1.100 tickets/mes.
