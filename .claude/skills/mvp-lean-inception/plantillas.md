# Plantillas del Lean Inception

Formato del archivo `docs/mvps/MVP<NN>-<tres-palabras>/MVP<NN>-<tres-palabras>-v<N>.md`. **Mantén estos encabezados, ids y
columnas tal cual**: las skills de prototipo y de specs leen este archivo. Puedes agregar filas, no
cambiar la estructura.

````markdown
# MVP01 · <Tres palabras> · v1

| Campo | Valor |
|---|---|
| Id | MVP01 |
| Versión | v1 |
| Versión anterior | — (o MVP01-…-v1.md) |
| Qué cambió | — (en v2 o más: resumen de los cambios) |
| Fecha | AAAA-MM-DD |
| Estado | En curso / Cerrado |
| Entrada | <ruta del documento o la frase> |
| Facilitó | <persona> (asistido por <herramienta>:<modelo>) |
````

Después de la ficha va el avance, y luego las secciones de abajo, en este orden.

````markdown
## Avance

| Campo | Valor |
|---|---|
| Paso actual | <Kick-off, 1. Visión del producto … 10. Showcase> |
| Situación | Esperando respuesta / Aprobado, sigue el próximo paso / Completo |
| Pregunta pendiente | <la pregunta hecha al usuario que aún no responde, o —> |
| Última actualización | AAAA-MM-DD HH:MM |

- [ ] Kick-off
- [ ] 1. Visión del producto
- [ ] 2. Es / No es / Hace / No hace
- [ ] 3. Objetivos del producto
- [ ] 4. Personas
- [ ] 5. Journeys
- [ ] 6. Features
- [ ] 7. Revisión
- [ ] 8. Secuenciador
- [ ] 9. Canvas MVP
- [ ] 10. Showcase
````

Una sección con un borrador sin aprobar lleva la marca "(borrador, sin aprobar)" junto a su título.

Todo se trabaja en una sola sesión corta. En cada actividad, anota también las preguntas que se
hicieron para cuestionar el valor y la decisión que tomó el usuario.

Cada línea lleva su fuente entre paréntesis: la sección o el ID del documento de entrada, o "usuario"
si viene de una respuesta en la sesión. Sin fuente: **[Pendiente]** con la pregunta.

## Kick-off

- Patrocinador y frase de apertura:
- ¿Qué tiene que pasar al final de la sesión para que valga la pena?
- Entrada (documento o frase):
- Inventario (lo que da por hecho, decisiones ya tomadas, supuestos, fuera de alcance):

## 1. Visión del producto

| Parte | Pregunta guía | Contenido | Fuente |
|---|---|---|---|
| Para (cliente final) | ¿Para quién estás haciendo esto? | | |
| Quien (problema) | ¿Cuáles son los problemas que quieres resolver? | | |
| El (nombre) | Nombra tu producto | | |
| Es un (tipo de producto) | ¿Qué tipo de producto es? (aplicación web, app móvil, API o servicio, plataforma interna, integración entre sistemas, bot o asistente conversacional, u otro) | | |
| Que (beneficio clave) | ¿Por qué lo usarías? | | |
| A diferencia de | ¿Cuál es la alternativa actual o de la competencia? | | |
| Nuestro producto (diferencia clave) | ¿En qué se diferencia? | | |

> Para …, quien …, el … es un … que … A diferencia de …, nuestro producto …

## 2. Es / No es / Hace / No hace

| Es | No es |
|---|---|
| | |

| Hace | No hace |
|---|---|
| | |

## 3. Objetivos del producto

| Id | Grupo (título = objetivo) | Ideas agrupadas | Fuente |
|---|---|---|---|
| O-01 | | | |

## 4. Personas

| Id | Nombre | Perfil | Comportamiento | Necesidades | Fuente |
|---|---|---|---|---|---|
| P-01 | | | | | |

## 5. Journeys

Un bloque por journey.

### J-01 · <persona> · <objetivo>

| Paso | Qué hace la persona | ¿Contacto con el producto? |
|---|---|---|
| 1 | | Sí / No |

## 6. Features

| Id | Feature | Journey y paso (J-01 · 2) | Objetivo o necesidad | Fuente |
|---|---|---|---|---|
| F-01 | | | | |

## 7. Revisión

| Feature (id) | Color | E (1–3) | $ (1–3) | ♥ (1–3) | Razón (propuesta IA) |
|---|---|---|---|---|---|

Color: verde, amarillo, rojo, o rojo con X (no apta para el MVP).

## 8. Secuenciador

| Ola | Features (ids) | ≤3 | ≤1 roja | 3 tarjetas no todas amarillas o rojas | E ≤5 | $ ≥4 | ♥ ≥4 | Dependencias en olas previas | MVP / incremento |
|---|---|---|---|---|---|---|---|---|---|

## 9. Canvas MVP

| Bloque | Pregunta | Contenido |
|---|---|---|
| Propuesta | ¿Cuál es la propuesta de este MVP? | |
| Personas segmentadas | ¿Para quién es? ¿Se puede probar con un grupo menor? (ids P-NN) | |
| Journeys | ¿Qué journeys mejora este MVP? (ids J-NN) | |
| Features | ¿Qué construimos? ¿Qué acciones se simplifican o mejoran? (ids F-NN) | |
| Resultado esperado | ¿Qué aprendizaje o resultado buscamos? | |
| Métricas | ¿Cómo medimos los resultados de este MVP? | |
| Costo y cronograma | ¿Cuál es el costo y la fecha esperados? ¿Cuándo miramos los datos? ¿Hay restricciones de fecha? | |

## 10. Showcase

Visión · objetivos · canvas MVP · secuenciador · decisiones para registrar · parking lot · pendientes ·
contradicciones. Siguientes pasos: prototipar los journeys del MVP, y registrar las decisiones en
`docs/DECISIONS.md` antes de escribir specs.

## Decisiones para registrar

Se cita desde fuera como `MVP<NN> v<N> · D-NN`.

| Id | Decisión | Sale de (actividad · id) | Alternativas discutidas y por qué se descartaron | Afecta a (F-NN, J-NN) |
|---|---|---|---|---|

## Parking lot

| Tema | Actividad en que surgió |
|---|---|

## Glosario

| Término | Definición | Fuente |
|---|---|---|
