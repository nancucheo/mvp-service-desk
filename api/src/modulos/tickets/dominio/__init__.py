"""Entidades, enumeraciones, puerto y reglas de creación de tickets (Python puro)."""

from dataclasses import dataclass, replace
from datetime import datetime
from enum import StrEnum
from typing import Protocol

from modulos.tickets.dominio.errores import (
    ConflictoDeEstadoError,
    PermisoTicketError,
    TicketNoEncontradoError,
    ValidacionTicketError,
)
from modulos.tickets.dominio.permisos import (
    puede_crear,
    puede_tomar,
    puede_ver_cola,
    puede_ver_mis_tickets,
    puede_ver_ticket,
)

LARGO_MAX_TITULO = 120
LARGO_MAX_DESCRIPCION = 4000
VERSION_INICIAL = 1


class Estado(StrEnum):
    """Estados del ticket (ADR-003)."""

    ABIERTO = "abierto"
    EN_PROGRESO = "en_progreso"
    ESPERANDO_CONFIRMACION = "esperando_confirmacion"
    CERRADO = "cerrado"
    CANCELADO = "cancelado"


class Accion(StrEnum):
    """Acciones de la máquina de estados (ADR-003)."""

    CREAR = "crear"
    TOMAR = "tomar"
    SOLTAR = "soltar"
    REASIGNAR = "reasignar"
    RESOLVER = "resolver"
    CONFIRMAR = "confirmar"
    RECHAZAR = "rechazar"
    CANCELAR = "cancelar"


class TipoItil(StrEnum):
    """Tipo ITIL derivado de la categoría (S-03, S-04)."""

    INCIDENTE = "incidente"
    SOLICITUD_DE_SERVICIO = "solicitud_de_servicio"


@dataclass(frozen=True)
class Categoria:
    """Categoría del catálogo en lenguaje del solicitante."""

    id: str
    nombre: str
    tipo_itil: TipoItil
    plantilla: str
    orden: int


@dataclass(frozen=True)
class Ticket:
    """Estado actual de un ticket de soporte (ADR-007)."""

    id: int | None
    titulo: str
    descripcion: str
    categoria_id: str
    tipo_itil: TipoItil
    estado: Estado
    solicitante_id: str
    responsable_id: str | None
    creado_en: datetime
    actualizado_en: datetime
    version: int = VERSION_INICIAL


@dataclass(frozen=True)
class EventoTicket:
    """Registro inmutable de una acción sobre un ticket (ADR-004)."""

    ticket_id: int | None
    actor_id: str
    accion: Accion
    estado_anterior: Estado | None
    estado_nuevo: Estado
    responsable_anterior_id: str | None
    responsable_nuevo_id: str | None
    nota: str | None
    ocurrido_en: datetime
    id: int | None = None


@dataclass(frozen=True)
class DetalleDeTicket:
    """Ticket junto con el nombre de su categoría y su historial cronológico."""

    ticket: Ticket
    categoria_nombre: str
    eventos: list[EventoTicket]


@dataclass(frozen=True)
class ActorConsulta:
    """Identidad y perfil de quien consulta un ticket."""

    usuario_id: str
    perfil: str


@dataclass(frozen=True)
class ActorAccion:
    """Quién ejecuta una transición y en qué momento."""

    usuario_id: str
    perfil: str
    ahora: datetime


@dataclass(frozen=True)
class SolicitudDeTicket:
    """Datos de entrada para crear un ticket."""

    titulo: str
    descripcion: str
    categoria_id: str


@dataclass(frozen=True)
class ActorCreacion:
    """Quién crea el ticket y en qué momento."""

    solicitante_id: str
    perfil: str
    ahora: datetime


class RepositorioDeTickets(Protocol):
    """Puerto de persistencia para categorías, tickets y eventos (ADR-ST-013)."""

    async def listar_categorias(self) -> list[Categoria]: ...

    async def obtener_categoria(self, categoria_id: str) -> Categoria | None: ...

    async def crear(self, ticket: Ticket, evento: EventoTicket) -> Ticket: ...

    async def listar_tickets(self) -> list[Ticket]: ...

    async def listar_por_solicitante(self, solicitante_id: str) -> list[Ticket]: ...

    async def obtener_detalle(self, ticket_id: int) -> DetalleDeTicket | None: ...

    async def actualizar_con_evento(self, ticket: Ticket, evento: EventoTicket) -> Ticket: ...


def _validar_texto(valor: str, campo: str, maximo: int) -> str:
    limpio = valor.strip()
    if not limpio:
        raise ValidacionTicketError(campo, f"El campo {campo} es obligatorio.")
    if len(limpio) > maximo:
        raise ValidacionTicketError(campo, f"El campo {campo} admite hasta {maximo} caracteres.")
    return limpio


def crear_ticket(
    solicitud: SolicitudDeTicket,
    categoria: Categoria | None,
    actor: ActorCreacion,
) -> tuple[Ticket, EventoTicket]:
    """Valida permisos y datos y construye el ticket nuevo junto con su evento Crear."""
    if not puede_crear(actor.perfil):
        raise PermisoTicketError("Tu perfil no puede crear tickets.")
    titulo = _validar_texto(solicitud.titulo, "titulo", LARGO_MAX_TITULO)
    descripcion = _validar_texto(solicitud.descripcion, "descripcion", LARGO_MAX_DESCRIPCION)
    if categoria is None:
        raise ValidacionTicketError("categoria_id", "La categoría no es válida.")
    ticket = Ticket(
        id=None,
        titulo=titulo,
        descripcion=descripcion,
        categoria_id=categoria.id,
        tipo_itil=categoria.tipo_itil,
        estado=Estado.ABIERTO,
        solicitante_id=actor.solicitante_id,
        responsable_id=None,
        creado_en=actor.ahora,
        actualizado_en=actor.ahora,
    )
    evento = EventoTicket(
        ticket_id=None,
        actor_id=actor.solicitante_id,
        accion=Accion.CREAR,
        estado_anterior=None,
        estado_nuevo=Estado.ABIERTO,
        responsable_anterior_id=None,
        responsable_nuevo_id=None,
        nota=None,
        ocurrido_en=actor.ahora,
    )
    return ticket, evento


def tomar_ticket(ticket: Ticket, actor: ActorAccion) -> tuple[Ticket, EventoTicket]:
    """Transición Abierto → En progreso, asignando al agente como responsable (ADR-003)."""
    if not puede_tomar(actor.perfil):
        raise PermisoTicketError("Solo un agente puede tomar un ticket.")
    if ticket.estado != Estado.ABIERTO:
        raise ConflictoDeEstadoError("Solo se pueden tomar tickets en estado Abierto.")
    actualizado = replace(
        ticket,
        estado=Estado.EN_PROGRESO,
        responsable_id=actor.usuario_id,
        actualizado_en=actor.ahora,
        version=ticket.version + 1,
    )
    evento = EventoTicket(
        ticket_id=ticket.id,
        actor_id=actor.usuario_id,
        accion=Accion.TOMAR,
        estado_anterior=ticket.estado,
        estado_nuevo=Estado.EN_PROGRESO,
        responsable_anterior_id=ticket.responsable_id,
        responsable_nuevo_id=actor.usuario_id,
        nota=None,
        ocurrido_en=actor.ahora,
    )
    return actualizado, evento


__all__ = [
    "Accion",
    "ActorAccion",
    "ActorConsulta",
    "ActorCreacion",
    "Categoria",
    "ConflictoDeEstadoError",
    "DetalleDeTicket",
    "Estado",
    "EventoTicket",
    "LARGO_MAX_DESCRIPCION",
    "LARGO_MAX_TITULO",
    "PermisoTicketError",
    "RepositorioDeTickets",
    "SolicitudDeTicket",
    "Ticket",
    "TicketNoEncontradoError",
    "TipoItil",
    "ValidacionTicketError",
    "crear_ticket",
    "puede_crear",
    "puede_tomar",
    "puede_ver_cola",
    "puede_ver_mis_tickets",
    "puede_ver_ticket",
    "tomar_ticket",
]
