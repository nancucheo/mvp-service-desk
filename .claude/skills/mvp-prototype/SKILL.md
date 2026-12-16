---
name: mvp-prototype
description: >-
  Crea un prototipo navegable en HTML de los journeys del MVP, para probar sus
  hipótesis con las personas antes de construir. Toma un archivo de MVP de
  mvp-lean-inception (docs/mvps/MVPNN-…/MVPNN-…-vN.md) o cualquier MVP que
  cumpla su contrato mínimo: personas, journeys, features y canvas MVP. Úsala
  después de definir el MVP y antes de escribir specs. No la uses para escribir
  specs, elegir tecnología ni programar el producto.
metadata:
  author: JP (asistido por Claude:claude-opus-5-5)
  method: Lean Inception (Paulo Caroli) + MVP como experimento (Lean UX)
---
# mvp-prototype

Un prototipo no es el producto: es la forma más barata de probar si el MVP resuelve lo que promete,
con las personas que lo van a usar, antes de escribir specs y código. Esta skill lo arma en HTML
dentro del repositorio, para que cualquier persona lo abra en un navegador y cualquier agente lo lea
y lo edite.

**Formato: una sesión corta.** La IA propone, cuestiona para centrar el valor y avanza cuando el
usuario confirma, igual que en `mvp-lean-inception`.

## Reglas

- **Ciclo por paso:** propuesta breve → de 1 a 3 preguntas que cuestionen el valor → guarda el avance
  en el README del prototipo → **DETENTE** y espera la respuesta. Lo que el usuario decida manda.
- **Cuestionar para centrar el valor.** Por cada pantalla: ¿qué paso del journey sirve y qué
  hipótesis ayuda a probar? Si no sirve a ninguno, propón sacarla; si el usuario la quiere, respeta su
  decisión.
- **Nada fuera del MVP.** Solo los journeys y las features de las olas del MVP. Lo demás no se dibuja.
- **Usa los términos del glosario** en los textos de las pantallas.
- **Datos de ejemplo ficticios**, verosímiles y marcados como ejemplo. Nunca datos reales de personas.
- **No modifiques** el archivo del MVP. Lo que el prototipo enseñe (una feature que
  falta, un paso que sobra) va a la sección "Aprendizajes" del README del prototipo.
- **No escribe specs ni elige tecnología.** El HTML es un prototipo, no la base del producto.
- Escribe en el idioma de la entrada, conciso.

## Entrada: el contrato mínimo

Toma el archivo de MVP que indique el usuario. Si no indica ninguno, busca en `docs/mvps/`: si hay uno,
úsalo; si hay varios, muestra la lista (número, tres palabras, última versión y estado) y pregunta
cuál, proponiendo la versión más reciente del MVP más reciente. Un archivo en "Estado: En curso" se
puede usar, avisando que el MVP no está cerrado; una sección marcada "(borrador, sin aprobar)" cuenta
como faltante para el contrato. Si el usuario da otro documento que no viene de
`mvp-lean-inception`, chequéalo contra el mismo contrato.

| Necesita | Qué debe traer | En el archivo del MVP |
|---|---|---|
| Personas | Id, nombre y necesidades | § 4. Personas |
| Journeys del MVP | Id, persona, objetivo, pasos y cuáles tocan el producto | § 5. Journeys |
| Features del MVP | Id, descripción, journey y paso de donde salen | § 6. Features y § 8. Secuenciador (olas del MVP) |
| Hipótesis | Propuesta, resultado esperado y métricas del MVP | § 9. Canvas MVP |
| Opcional | Tipo de producto, glosario | § 1. Visión ("Es un") y Glosario |

Chequea el contrato antes de empezar:

- **Completo:** sigue.
- **Falta poco** (una o dos piezas): pregunta solo eso y sigue.
- **Falta casi todo** (por ejemplo, solo hay una idea): recomienda hacer antes `mvp-lean-inception`. Si
  el usuario prefiere seguir, trabaja en **modo exploratorio**: arma con él lo mínimo (una persona, un
  journey, sus pasos) y marca cada archivo "Prototipo exploratorio: sin MVP definido".

## Avance y retomar

El `README.md` del prototipo guarda en qué paso va la sesión, para retomarla en otra si se corta o se
hace muy larga.

- **Se crea en el paso 1**, con la ficha, el avance y el plan aprobado, y se actualiza en cada paso,
  no al final. Antes de detenerte en un punto de control, deja el avance en "Esperando respuesta",
  con la pregunta que hiciste. Cada journey terminado se marca al momento.
- **Retomar:** al empezar, si la carpeta `prototipo-v<N>/` del MVP elegido ya tiene un README con
  "Estado: En curso", ofrece retomarlo. Para retomar, lee el README y los HTML que ya existen (no la
  conversación anterior), resume en 2 a 4 líneas lo hecho y sigue desde el paso actual con el estilo
  del primer journey. No rehagas journeys terminados salvo que el usuario lo pida.
- **Carpeta sin README** (una sesión que se cortó antes de esta regla): si `prototipo-v<N>/` tiene
  HTML pero no README, trátala como "En curso". Reconstruye el avance desde los archivos que hay
  (qué journeys existen, si falta `index.html`), muéstralo y pide confirmación antes de escribir el
  README y seguir.
- Un prototipo con "Estado: Cerrado" no se modifica; para cambiarlo, se trabaja sobre una nueva
  versión del MVP.

## Pasos

### 1. Plan del prototipo

Muestra, en una tabla: journey → pasos con contacto → una pantalla por paso → features que muestra.
Propón la fidelidad según lo que hay que probar:

| Fidelidad | Cuándo | Cómo se ve |
|---|---|---|
| Baja | Probar el flujo: ¿se entiende el camino? | Grises, cajas y textos reales; sin estilo |
| Media (por defecto) | Probar si la persona completa la tarea | Layout claro, textos reales, navegación clicable |
| Alta | Probar la percepción o la confianza | Estilo visual cuidado, estados y mensajes completos |

Adapta el soporte al tipo de producto: web o plataforma interna → página; app móvil → marco de
teléfono de 390 × 844; bot o asistente → conversación simulada; API o integración → página que
muestra los intercambios paso a paso. Si no hay tipo de producto, pregúntalo con esas opciones.
Cuestiona: ¿qué pantalla puede no existir? ¿Qué hipótesis no prueba ninguna pantalla? Crea la
carpeta y el README con la ficha, el avance y el plan propuesto. **Punto de control.**

### 2. Primer journey

Construye el journey de mayor prioridad y muéstralo. Sirve para acordar el estilo antes de seguir.
**Punto de control.**

### 3. Resto de journeys

Uno por archivo, con el mismo estilo. Al terminar cada uno, una línea de resumen; detente solo si
algo cambió respecto del plan.

### 4. Guion de prueba y cierre

Completa el README del prototipo (abajo) con el mapa, el guion de prueba y los aprendizajes, y
muestra el reporte final. Al aprobarse, pon "Estado: Cerrado" y marca el avance como completo.
**Punto de control.**

## Salida

En la carpeta del MVP, junto a su archivo, una carpeta `prototipo-v<N>/` con la misma versión del
archivo que usaste:

```
docs/mvps/MVP01-registro-de-pedidos/
  MVP01-registro-de-pedidos-v1.md
  prototipo-v1/
    index.html
    j01-<objetivo-kebab>.html
    README.md
```

Cada versión del MVP tiene su propio prototipo; uno anterior no se sobrescribe. Crea la carpeta solo
cuando escribas su primer archivo. En modo exploratorio (sin archivo de MVP), usa
`docs/mvps/exploratorio-<tres-palabras>/prototipo-v1/`.

| Archivo | Contenido |
|---|---|
| `index.html` | Portada: id y versión del MVP, visión en una frase, hipótesis, y un enlace por journey con su persona |
| `j<nn>-<objetivo-kebab>.html` | Un journey: una pantalla por paso con contacto, navegación entre pasos |
| `README.md` | Ficha, avance, plan, mapa, guion de prueba y aprendizajes (abajo). Es lo que lee la skill de specs |

### README.md

- **Ficha:** origen (ruta del archivo del MVP, con id y versión), fidelidad, fecha y estado
  (En curso / Cerrado).
- **Avance:** paso actual, situación, pregunta pendiente, última actualización, y la lista de pasos
  y de journeys, marcados al terminarse:

  ```markdown
  ## Avance

  | Campo | Valor |
  |---|---|
  | Paso actual | <1. Plan … 4. Guion de prueba y cierre> |
  | Situación | Esperando respuesta / Aprobado, sigue el próximo paso / Completo |
  | Pregunta pendiente | <la pregunta hecha al usuario que aún no responde, o —> |
  | Última actualización | AAAA-MM-DD HH:MM |

  - [ ] 1. Plan del prototipo
  - [ ] 2. Primer journey: J-01
  - [ ] 3. Resto de journeys: J-02, J-03…
  - [ ] 4. Guion de prueba y cierre
  ```

- **Plan:** la tabla aprobada en el paso 1 (journey → pasos → pantallas → features) y el soporte.
- **Mapa:** tabla pantalla → journey y paso → features (F-NN) → hipótesis.
- **Guion de prueba:** por journey, la tarea que se le pide a la persona, qué observar y qué cuenta
  como éxito según las métricas del canvas.
- **Aprendizajes:** lo que el prototipo dejó ver y podría cambiar el MVP. Lo decide el usuario. Si un
  aprendizaje cambia o agrega una decisión, márcalo con «Cambia una decisión (D-NN)» o «Decisión
  nueva»: no se registra desde aquí, sino a través de la nueva versión del MVP y su tabla «Decisiones
  para registrar».

## Reglas del HTML

- **Autónomo:** un archivo por journey, con su CSS y su JavaScript adentro. Sin build, sin
  dependencias, sin CDN ni red: se abre con doble clic y funciona sin conexión.
- **Navegable:** cada paso es una sección; se avanza con botones o enlaces reales. El estado se
  simula en memoria con JavaScript; no hay backend ni lógica de negocio real.
- **Trazable:** cada pantalla lleva un comentario `<!-- J-01 · paso 2 · F-03 -->` y un pequeño rótulo
  visible con el journey y el paso, que se puede ocultar.
- **Accesible:** `<button>`, `<a href>`, `<label>` con su `<input>`; contraste de texto 4.5:1;
  objetivos táctiles de 44 px o más; funciona a ancho de teléfono si es web.
- **Diseño sobrio y consistente:** tipografía del sistema, un color de acento, espaciado regular.
  Sin degradados decorativos, emojis ni relleno tipo lorem ipsum: lo que no se sabe va como
  [Pendiente].

## Reporte final

Archivos creados, journeys y pantallas cubiertos, hipótesis que el prototipo permite probar y cuáles
no, pendientes, y aprendizajes. Termina indicando el siguiente paso: escribir las specs con
`mvp-to-specs`, a partir del archivo del MVP y de este prototipo.
