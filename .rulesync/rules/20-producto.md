---
root: true
targets: ["*"]
description: "Reglas del producto Service Desk"
globs: ["**/*"]
---

# Reglas del producto: Service Desk

Primera versión de un sistema de tickets para una organización de unas 800 personas que hoy gestiona sus
solicitudes de soporte por correo y planillas. El enunciado está en `docs/ejercicio_tecnico.md`: es la
entrada del MVP y no se modifica.

## Lo que fija el enunciado

- **Alcance mínimo:** un solicitante crea un ticket (título, descripción, categoría); un agente ve la cola,
  toma un ticket y cambia su estado; se sabe qué pasó con cada ticket y cuándo; hay al menos dos perfiles
  con vistas distintas (solicitante y agente).
- **Alcance opcional:** a lo más dos. Cada opcional que se descarta se explica en `docs/DECISIONS.md`.
- La autenticación puede ser simulada y el despliegue es opcional. No se evalúa el diseño visual: la
  interfaz tiene que ser funcional y clara.
- El tiempo es acotado: si algo no cabe, se deja fuera y se explica. No propongas trabajo que no salga del
  MVP vigente.

## Fuentes de verdad

Además de las del starter, el enunciado manda en alcance y entregables. Si el MVP o un ADR lo contradice,
detente y avisa.

## Decisiones del producto

- Se toman en el MVP y se registran con la skill `decisions-record`: cada una termina en
  `docs/DECISIONS.md` como `ADR-NNN` o como «no registrada», con su razón.
- `docs/DECISIONS.md` responde, en sus secciones, lo que pide el enunciado: modelo de datos, máquina de
  estados, opcionales descartados, escala y deuda técnica. Cuando un ADR decide algo de esos temas,
  enlázalo desde su sección.
- Los supuestos (`S-NN`) van en `docs/DECISIONS.md`: lo que el enunciado no dice y se decidió suponer.
- Los `ADR-ST-NNN` no se tocan. Si una decisión del producto choca con uno, detente y avisa.

## Marca

- Si la interfaz, los datos de ejemplo o los textos necesitan el nombre de una organización, usa
  **CoFake**.

## Convenciones de dominio

Se agregan a medida que los ADR las fijen.

- **Nombres:** usa los del glosario del MVP vigente: estados Abierto, En progreso, Esperando
  confirmación, Cerrado y Cancelado; acciones Crear, Tomar, Soltar, Reasignar, Resolver, Confirmar,
  Rechazar y Cancelar (ADR-003).
- **Transiciones y permisos:** se validan en el backend, en un solo lugar del dominio del ticket; la
  interfaz solo muestra las acciones permitidas (ADR-003).
- **Acción y evento juntos:** toda acción guarda el cambio del ticket y su evento en la misma operación;
  los eventos no se modifican ni se borran (ADR-004).
- **Quién ve qué:** el solicitante solo ve sus tickets y su historial; el dashboard es solo del perfil
  agente (ADR-002, ADR-004). Cada regla suma su fila a la matriz de permisos.
- **Métricas:** se calculan desde los eventos, no desde columnas del ticket (ADR-005).
- **Errores en OpenAPI:** toda ruta de `api/` que exija sesión o lance `HTTPException` (`401`, `403`,
  `404`, `409`) declara `responses=respuestas_problema(...)` de `plataforma/errores.py` y regenera
  `docs/openapi.json` con `make openapi` (ADR-ST-010).
- **Textos obligatorios en la API:** usa `texto_obligatorio(largo_max)` de `plataforma/esquemas.py`
  (`strip_whitespace=True`, `min_length=1` y `pattern=r"\S"`) para que el JSON Schema en OpenAPI
  coincida con la validación en runtime y no dispare `ST202` en Schemathesis (ADR-008, ADR-ST-010).
- **Validación de contrato antes de PR:** siempre que cambie `docs/openapi.json`, corre `make seguridad`
  (o Schemathesis contra `/repo/docs/openapi.json`) antes de abrir o subir el PR.