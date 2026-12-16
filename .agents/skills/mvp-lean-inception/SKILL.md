---
name: mvp-lean-inception
description: >-
  Guía el desarrollo de producto con un Lean Inception (método de Paulo Caroli)
  en una sola sesión corta, a partir de un documento introductorio o de una
  frase: la IA facilita cada actividad, cuestiona las decisiones para centrarlas
  en el valor y llega al MVP y sus incrementos con el secuenciador y el canvas
  MVP. Úsala para definir el MVP y partirlo en olas antes de prototipar o
  escribir specs. No la uses para diseñar interfaces o arquitectura, elegir
  tecnología, escribir specs ni programar.
metadata:
  author: JP (asistido por Claude:claude-opus-5-5)
  method: Lean Inception, Paulo Caroli
---
# mvp-lean-inception

Lean Inception es un taller que combina Design Thinking y Lean Startup para decidir el MVP: la versión
más simple del producto que se pone a disposición de los usuarios para validar hipótesis de negocio.
Trata del **producto**, no de interfaces, arquitectura ni tecnología.

**Formato: una sola sesión corta** con el usuario, no un taller de varios días. La IA hace de
facilitadora: explica en una línea para qué sirve cada actividad, propone un borrador desde la
entrada, **cuestiona** las decisiones para centrarlas en el valor y avanza cuando el usuario confirma.

## Reglas

- **Ciclo por actividad:** (1) una línea sobre para qué sirve; (2) borrador desde la entrada, con la
  fuente de cada línea; (3) de 1 a 3 preguntas que cuestionen el valor (cada actividad trae las
  suyas); (4) guarda el avance en el archivo; (5) **DETENTE** y espera la respuesta. Lo que el usuario decida manda sobre la entrada.
  Mantén cada paso breve: la sesión completa debe ser corta.
- **Cuestionar para centrar el valor.** Pregunta por qué algo importa, qué pasa si se deja fuera y
  cómo se sabría que funcionó. Si una respuesta no se apoya en un objetivo, una persona o un problema,
  dilo una vez con tu razón y luego respeta la decisión del usuario.
- **La entrada y las respuestas del usuario son la única fuente.** Lo que no esté ahí va como
  **[Pendiente]**, con la pregunta concreta. No completes con supuestos propios.
- **Los puntajes son del usuario.** Color, esfuerzo, valor de negocio y valor de UX los propone la IA
  con una razón de una línea, marcados como propuesta, y el usuario los confirma.
- Lo que la entrada declara **fuera de alcance** no entra como feature: va a "No es / No hace" con su
  fuente.
- **Parking lot:** todo tema que salga del foco de la actividad se anota ahí, sin discutirlo.
- **Decisiones para registrar:** cuando el usuario decide algo que afecta a más de una feature, o fija
  una regla de negocio, un alcance o un descarte, anótalo en el momento en la sección «Decisiones para
  registrar», con un id (D-01, D-02…). Cada fila lleva la decisión, de qué actividad salió, las
  alternativas que se discutieron con la razón del usuario para descartarlas, y a qué features o
  journeys afecta. No inventes alternativas ni razones: si no se discutieron, escribe «no se
  discutieron». Esta sección es la entrada con que el proyecto registra sus decisiones (por ejemplo, en
  `docs/DECISIONS.md`); la skill no escribe fuera del archivo del MVP.
- **Glosario:** cada término del dominio que aparezca se anota con su definición, tomada de la entrada
  o del usuario. Las skills que siguen usan esos mismos términos.
- No modifiques los documentos de entrada. Si algo choca con una decisión que un documento marca como
  ya tomada, anótalo como contradicción y no la resuelvas.
- Escribe en el idioma de la entrada, conciso.

## Entrada

La sesión arranca con una de estas dos entradas:

- **Un documento introductorio** (enunciado, brief, pitch), por ejemplo `docs/ejercicio_tecnico.md`.
  Es la fuente principal.
- **Una frase** que describe la idea. La sesión parte de ella: la IA pregunta más y más líneas quedan
  [Pendiente] hasta que el usuario responda.

Si el usuario no da ninguna, pídele una de las dos antes de empezar. Si indica documentos adicionales
(decisiones ya tomadas, investigaciones, notas), léelos como contexto: no son obligatorios.

## Resultado: el archivo del MVP

La sesión deja un archivo de MVP, que es el contrato con las skills de prototipo y de specs. Cada MVP
tiene su carpeta en `docs/mvps/` (configurable), y ahí quedan todas sus versiones:

```
docs/mvps/
  MVP01-registro-de-pedidos/
    MVP01-registro-de-pedidos-v1.md
    MVP01-registro-de-pedidos-v2.md
    prototipo-v1/        (lo crea mvp-prototype)
    specs-v1.md          (lo crea mvp-to-specs)
  MVP02-…/
```

- **`MVP<NN>`**: número del MVP, con dos dígitos. Un MVP distinto (otra iniciativa u otro resultado
  que se quiere sacar) toma el número siguiente al mayor que exista en `docs/mvps/`.
- **`<tres-palabras>`**: lo que se quiere sacar, resumido en tres palabras, en minúsculas, sin tildes
  y separadas por guiones. La IA las propone desde la entrada en el kick-off y el usuario las
  confirma. La carpeta se llama `MVP<NN>-<tres-palabras>`.
- **`v<N>`**: versión. Rehacer o ajustar un MVP cerrado crea un archivo nuevo en la misma carpeta,
  partiendo de la versión anterior; **una versión cerrada nunca se modifica**. Cada archivo
  lleva el nombre completo (`MVP01-registro-de-pedidos-v2.md`, no `v2.md`), para que se reconozca
  fuera de su carpeta.
- **Sin andamiaje vacío:** crea la carpeta del MVP solo cuando escribe su primer archivo, y ninguna
  otra subcarpeta.

El archivo usa **exactamente** los encabezados, ids y tablas de [plantillas.md](plantillas.md), con su
ficha y su avance al inicio. Es el único archivo que esta skill escribe.

## Avance y retomar

El archivo del MVP guarda en qué paso va la sesión, para retomarla en otra si se corta o se hace muy
larga.

- **Sección `## Avance`**, justo después de la ficha (formato en las plantillas): paso actual,
  situación, pregunta pendiente, última actualización y la lista de actividades hechas.
- **Se escribe en cada paso, no al final.** Antes de detenerte en un punto de control, guarda el
  borrador en su sección marcado "(borrador, sin aprobar)" y deja el avance en "Esperando respuesta",
  con la pregunta que hiciste. Al aprobarse, quita la marca, marca la actividad como hecha y apunta el
  avance a la siguiente. El parking lot y el glosario también se guardan en el momento.
- **Retomar:** al empezar, si en `docs/mvps/` hay un archivo con "Estado: En curso", ofrece retomarlo
  antes de crear otro. Para retomar, lee solo el archivo (no la conversación anterior), resume en
  3 a 5 líneas lo ya cerrado y sigue desde el paso actual; si había una pregunta pendiente, repítela.
  No rehagas actividades cerradas salvo que el usuario lo pida.
- **Retomar continúa la misma versión:** una versión "En curso" se sigue escribiendo; una "Cerrado"
  no se toca.
- **Nueva versión y decisiones:** una versión nueva parte de la tabla «Decisiones para registrar» de la
  anterior. Conserva los ids de las que siguen vigentes, marca con `(v<N>)` las nuevas o cambiadas, y
  deja las que se reemplazan con «Reemplazada por D-NN».

## Actividades

### Kick-off

Si hay un MVP "En curso", ofrece retomarlo (ver "Avance y retomar"). Si no, explica el formato y el
concepto de MVP en dos líneas. El usuario es el patrocinador: si la entrada
fue un documento, pídele una frase sobre la iniciativa; si fue una frase, esa es la apertura. Revisa
`docs/mvps/`: si ya hay MVPs, pregunta si es un MVP nuevo o una nueva versión de uno existente (y de
cuál). Propón las tres palabras y muestra la ruta del archivo. Lee la entrada y abre el archivo
con la ficha y el inventario: lo que la entrada da por hecho, decisiones ya tomadas,
supuestos y fuera de alcance, cada uno con su fuente. Cuestiona: ¿qué tiene que pasar al final de esta
sesión para que haya valido la pena? **Punto de control.**

### 1. Visión del producto

Completa las siete partes: **Para** (cliente final) · **Quien** (problema que se necesita resolver) ·
**El** (nombre del producto) · **Es un** (tipo de producto: aplicación web, app móvil, API o servicio,
plataforma interna, integración entre sistemas, bot o asistente conversacional, u otro) · **Que**
(beneficio clave, razón para usarlo) · **A diferencia de** (alternativa actual o de la competencia) ·
**Nuestro producto** (diferencia clave). Al preguntar por el tipo de producto, muestra esas opciones.
Consolida una frase homogénea. Cuestiona: ¿el problema es del usuario o nuestro? ¿La diferencia clave
es real frente a la alternativa actual? **Punto de control.**

### 2. Es / No es / Hace / No hace

Cuatro cuadrantes; agrupa las notas parecidas. Decidir qué NO hacer importa tanto como decidir qué
hacer. Cuestiona: ¿qué nos pedirán que dejamos fuera a propósito, y por qué? **Punto de control.**

### 3. Objetivos del producto

Si hubiera que resumir el producto en tres objetivos de negocio, ¿cuáles serían? Agrupa las ideas por
similitud y pon un título a cada grupo: cada título es un objetivo. Cuestiona: ¿es un objetivo o una
feature disfrazada? ¿Cómo sabremos que se cumplió? **Punto de control.**

### 4. Personas

Cada persona con nombre, perfil, comportamiento y necesidades. Una persona describe no solo la
función del usuario, sino también sus características y necesidades. Junta las parecidas.
Cuestiona: ¿quién sufre más el problema? ¿Alguna persona puede quedar fuera del MVP?
**Punto de control.**

### 5. Journeys del usuario

Por cada persona: ¿qué objetivo quiere lograr? Describe paso a paso hasta que lo logra, y marca los
pasos que son contacto con el producto. Cuestiona: ¿en qué paso está el dolor? ¿Algún paso existe
solo porque lo imaginamos y no está en la entrada? **Punto de control.**

### 6. Brainstorming de features

Recorre cada journey paso a paso: si la persona intenta hacer algo, el producto necesita una feature
para eso. Una feature es una acción o interacción del usuario con el producto, descrita lo más simple
posible, y cumple un objetivo de negocio, una necesidad de una persona o un paso del journey. Cada
feature lleva un id (F-01, F-02…) y el journey y paso de donde salió. Cuestiona: ¿qué objetivo mueve?
¿Se podría validar sin construirla? **Punto de control.**

### 7. Revisión técnica, de negocio y de UX

Para cada feature:

- **Color** según el nivel de confianza del equipo: verde, amarillo o rojo. Una feature marcada
  **roja con X** no es apta para el MVP.
- **Marcas de 1 a 3**: esfuerzo (E), valor de negocio ($) y valor de UX (♥).

Los desacuerdos y dudas que aparezcan van como [Pendiente]. Cuestiona: ¿por qué ese valor y no uno
menor? ¿Qué haría falta para que una roja fuera verde? **Punto de control.**

### 8. Secuenciador

Pide al usuario que elija la primera feature y luego ordena el resto en olas. Cada ola cumple las
seis reglas:

1. Máximo 3 tarjetas.
2. Máximo 1 tarjeta roja.
3. Si tiene 3 tarjetas, no pueden ser todas amarillas o rojas.
4. Esfuerzo total de 5 E o menos.
5. Valor total de 4 $ o más y de 4 ♥ o más.
6. Si una tarjeta depende de otra, la otra va en una ola anterior.

Muestra el chequeo de reglas por ola. El usuario identifica qué olas forman el MVP; las siguientes
son incrementos. Cuestiona: ¿la primera ola deja aprender algo por sí sola? Con la mitad del tiempo,
¿qué sacarías? **Punto de control.**

### 9. Canvas MVP

Un canvas para el MVP y, si el usuario lo pide, uno por incremento. Siete bloques: propuesta,
personas segmentadas, journeys, features, resultado esperado, métricas y costo y cronograma (preguntas
en las plantillas). Lo que la entrada no trae, como métricas o costo, queda [Pendiente]. Cuestiona:
¿qué resultado de la métrica nos haría cambiar de rumbo? ¿La hipótesis puede resultar falsa?
**Punto de control.**

### 10. Showcase

Cierra el archivo con un resumen para quien no estuvo: visión, objetivos, canvas MVP, secuenciador,
decisiones para registrar, parking lot, pendientes y contradicciones. Antes de cerrar, muestra la tabla
de decisiones para registrar y pide al usuario que la confirme: es lo que llegará al registro de
decisiones del proyecto. Después, pon la ficha en "Estado: Cerrado" y marca el avance como completo. En una v1, si las tres
palabras ya no describen lo que se quiere sacar, propón renombrar la carpeta y el archivo antes de
cerrar; desde la v2 el nombre no cambia. Termina indicando los siguientes pasos: prototipar los journeys del MVP con
`mvp-prototype`, con la ruta del archivo, y registrar las decisiones de la versión que se vaya a
especificar en el registro de decisiones del proyecto (`docs/DECISIONS.md`) antes de escribir specs:
`mvp-to-specs` lo comprueba.
