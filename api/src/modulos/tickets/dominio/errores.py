"""Errores de dominio del módulo tickets (Python puro)."""


class ValidacionTicketError(Exception):
    """Un dato del ticket no cumple las reglas de negocio."""

    def __init__(self, campo: str, mensaje: str) -> None:
        super().__init__(mensaje)
        self.campo = campo
        self.mensaje = mensaje


class PermisoTicketError(Exception):
    """El perfil no tiene permiso para ejecutar la acción solicitada."""

    def __init__(self, mensaje: str) -> None:
        super().__init__(mensaje)
        self.mensaje = mensaje


class TicketNoEncontradoError(Exception):
    """El ticket no existe o no es visible para la persona."""

    def __init__(self, ticket_id: int) -> None:
        super().__init__(f"Ticket no encontrado: {ticket_id}")
        self.ticket_id = ticket_id


class ConflictoDeEstadoError(Exception):
    """La transición no aplica al estado actual del ticket o hubo conflicto de versión."""

    def __init__(self, mensaje: str) -> None:
        super().__init__(mensaje)
        self.mensaje = mensaje
