"""Casos de uso del módulo tickets (ADR-003, ADR-004)."""

from modulos.tickets.dominio import (
    ActorCreacion,
    Categoria,
    PermisoTicketError,
    RepositorioDeTickets,
    SolicitudDeTicket,
    Ticket,
    crear_ticket,
    puede_crear,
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
