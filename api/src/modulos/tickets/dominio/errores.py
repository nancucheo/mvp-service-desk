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
