# Service Desk

Primera versión de un sistema de tickets para una organización de unas 800 personas que hoy gestiona sus
solicitudes de soporte por correo y planillas. Es la respuesta a un ejercicio técnico; el enunciado está
en [docs/ejercicio_tecnico.md](docs/ejercicio_tecnico.md).

Se construyó con agentes de IA. Qué se delegó, dónde intervino JP y qué salidas se rechazaron está en
[docs/AI-USAGE.md](docs/AI-USAGE.md). Las decisiones, en [docs/DECISIONS.md](docs/DECISIONS.md).

## Punto de partida (trabajo previo, antes del reloj)

El reloj empezó el 16-dic-2026 a las 10:30 (hora de Chile). Antes se prepararon dos repos públicos, y este
parte de ellos sin modificarlos:

| Repo | Versión | Qué trae |
|---|---|---|
| [mvp-starter-python](https://github.com/nancucheo/mvp-starter-python) | `v1.0.0` (`df03e1f`) | El arnés, sin producto: FastAPI en Python Workers y React + TypeScript en un solo Worker de Cloudflare con D1; desarrollo en Docker; CI con calidad y seguridad; OpenSpec; reglas, permisos, hooks y MCP para agentes con rulesync; las skills `dev-backend-python`, `dev-frontend-react` y `open-pr`; y sus decisiones `ADR-ST-001` a `ADR-ST-017` |
| [skills-tools](https://github.com/nancucheo/skills-tools) | `v1.0.0` (`f94924d`) | Las skills del método: `mvp-lean-inception` (MVP), `mvp-prototype` (prototipo) y `mvp-to-specs` (del MVP a un change de OpenSpec por ola) |
| Proyecto de ensayo anterior (privado) | 14-dic-2026 | Las investigaciones `INV-001` a `INV-004` de `docs/research/`, con su fecha original. Sus decisiones no se traen: el MVP y los ADR se rehacen aquí |

Se hace con el reloj en marcha todo lo que el starter no trae: el MVP, el prototipo, las decisiones de
producto (`ADR-NNN`), las specs, la sesión, el estilo de la interfaz y todo el código del producto. En
`docs/DECISIONS.md`, los `ADR-ST-NNN` son trabajo previo.

## Cómo levantarlo

Requisitos: Docker y Node.js 22.22 o superior.

```bash
cp api/.dev.vars.example api/.dev.vars
npm ci
make up        # app en http://localhost:5173 y API en http://localhost:8787
```

Pruebas: `make lint test acceptance`. Los demás comandos: `make help`.

## Estado

- **Construido (Olas 1 a 3):** acceso simulado («Entrar como» con perfiles solicitante y agente y cookie `HttpOnly`), creación de tickets con catálogo de 7 categorías ITIL y plantillas precargadas, cola de tickets ordenada por estado y antigüedad, detalle del ticket con historial de eventos inmutables, acción **Tomar** (`Abierto` → `En progreso` con concurrencia optimista) y vista **Mis tickets** para solicitantes. Verificado con `make lint test acceptance` (40 pruebas en verde).
- **Fuera por corte de tiempo (Olas 4 a 6):** acciones *Resolver*, *Confirmar*/*Rechazar*, *Soltar*, *Cancelar*, *Reasignar* y el *Dashboard de métricas*. Están definidos en [docs/DECISIONS.md](docs/DECISIONS.md), planificados en [specs-v1.md](docs/mvps/MVP01-tickets-de-soporte/specs-v1.md) y navegables en el [prototipo HTML v1](docs/mvps/MVP01-tickets-de-soporte/prototipo-v1/README.md).
- **Despliegue:** ejecución local en Docker (`make up`) emulando Cloudflare Workers y D1; el despliegue productivo quedó como opcional según el enunciado.