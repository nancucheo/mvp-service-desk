"""Casos de uso del módulo tickets (ADR-003, ADR-004)."""

from modulos.tickets.dominio import (
    ActorConsulta,
    ActorCreacion,
    Categoria,
    DetalleDeTicket,
    PermisoTicketError,
    RepositorioDeTickets,
    SolicitudDeTicket,
    Ticket,
    TicketNoEncontradoError,
    crear_ticket,
    puede_crear,
    puede_ver_cola,
    puede_ver_ticket,
)


async def listar_categorias(repo: RepositorioDeTickets) -> list[Categoria]:
    """Devuelve el catálogo de categorías en su orden."""
    return await repo.listar_categorias()


async def crear_ticket_servicio(
    repo: RepositorioDeTickets,
    solicitud: SolicitudDeTicket,
    actor: ActorCreacion,
) -> Ticket:
    """Valida permiso, busca categoría, crea ticket + evento y los persiste."""
    if not puede_crear(actor.perfil):
        raise PermisoTicketError("Tu perfil no puede crear tickets.")
    categoria = await repo.obtener_categoria(solicitud.categoria_id)
    ticket, evento = crear_ticket(solicitud, categoria, actor)
    return await repo.crear(ticket, evento)


async def listar_cola_servicio(repo: RepositorioDeTickets, perfil: str) -> list[Ticket]:
    """Devuelve todos los tickets para el perfil agente (F-06)."""
    if not puede_ver_cola(perfil):
        raise PermisoTicketError("Solo un agente puede consultar la cola de tickets.")
    return await repo.listar_tickets()


async def obtener_detalle_servicio(
    repo: RepositorioDeTickets,
    ticket_id: int,
    actor: ActorConsulta,
) -> DetalleDeTicket:
    """Devuelve el detalle y su historial si la persona tiene visibilidad (F-04)."""
    detalle = await repo.obtener_detalle(ticket_id)
    if detalle is None:
        raise TicketNoEncontradoError(ticket_id)
    if not puede_ver_ticket(actor.perfil, actor.usuario_id, detalle.ticket.solicitante_id):
        raise TicketNoEncontradoError(ticket_id)
    return detalle
