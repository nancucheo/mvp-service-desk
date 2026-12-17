"""Rutas HTTP del módulo tickets (ADR-003, ADR-004, ADR-007, ADR-008)."""

from dataclasses import dataclass
from http import HTTPStatus
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Response
from fastapi.exceptions import RequestValidationError
from pydantic import AwareDatetime, BaseModel, ConfigDict, StringConstraints

from modulos.identidad import Usuario, UsuarioActualDep, UsuarioResumen, obtener_resumenes_por_ids
from modulos.tickets.dominio import (
    LARGO_MAX_DESCRIPCION,
    LARGO_MAX_TITULO,
    ActorCreacion,
    Categoria,
    PermisoTicketError,
    ValidacionTicketError,
    Estado,
    SolicitudDeTicket,
    Ticket,
    TipoItil,
)
from modulos.tickets.repositorio import RepositorioD1DeTickets
from modulos.tickets.servicio import crear_ticket_servicio, listar_categorias
from plataforma.d1 import BaseDeDatos
from plataforma.dependencias import BaseDeDatosDep, RelojDep
from plataforma.reloj import Reloj

LARGO_MAX_CATEGORIA_ID = 40

router = APIRouter(prefix="/api", tags=["tickets"])


class CategoriaSalida(BaseModel):
    """Categoría del catálogo en lenguaje del solicitante."""

    id: str
    nombre: str
    tipo_itil: TipoItil
    plantilla: str


class TicketNuevo(BaseModel):
    """Datos de entrada para crear un ticket (ADR-008)."""

    model_config = ConfigDict(extra="forbid")

    titulo: Annotated[
        str,
        StringConstraints(strip_whitespace=True, min_length=1, max_length=LARGO_MAX_TITULO),
    ]
    descripcion: Annotated[
        str,
        StringConstraints(strip_whitespace=True, min_length=1, max_length=LARGO_MAX_DESCRIPCION),
    ]
    categoria_id: Annotated[
        str,
        StringConstraints(strip_whitespace=True, min_length=1, max_length=LARGO_MAX_CATEGORIA_ID),
    ]


class TicketSalida(BaseModel):
    """Representación pública de un ticket."""

    id: int
    titulo: str
    descripcion: str
    categoria_id: str
    tipo_itil: TipoItil
    estado: Estado
    solicitante: UsuarioResumen
    responsable: UsuarioResumen | None
    creado_en: AwareDatetime
    actualizado_en: AwareDatetime


@dataclass(frozen=True)
class _ContextoTickets:
    db: BaseDeDatos
    reloj: Reloj
    usuario: Usuario


def _obtener_contexto(
    db: BaseDeDatosDep,
    reloj: RelojDep,
    usuario: UsuarioActualDep,
) -> _ContextoTickets:
    return _ContextoTickets(db=db, reloj=reloj, usuario=usuario)


ContextoTicketsDep = Annotated[_ContextoTickets, Depends(_obtener_contexto)]


def _categoria_a_salida(categoria: Categoria) -> CategoriaSalida:
    return CategoriaSalida(
        id=categoria.id,
        nombre=categoria.nombre,
        tipo_itil=categoria.tipo_itil,
        plantilla=categoria.plantilla,
    )


def _ticket_a_salida(ticket: Ticket, usuarios: dict[str, UsuarioResumen]) -> TicketSalida:
    assert ticket.id is not None  # noqa: S101 — el repositorio siempre asigna id al crear
    solicitante = usuarios[ticket.solicitante_id]
    responsable = usuarios[ticket.responsable_id] if ticket.responsable_id else None
    return TicketSalida(
        id=ticket.id,
        titulo=ticket.titulo,
        descripcion=ticket.descripcion,
        categoria_id=ticket.categoria_id,
        tipo_itil=ticket.tipo_itil,
        estado=ticket.estado,
        solicitante=solicitante,
        responsable=responsable,
        creado_en=ticket.creado_en,
        actualizado_en=ticket.actualizado_en,
    )


@router.get(
    "/categorias",
    response_model=list[CategoriaSalida],
    summary="Lista el catálogo de categorías en su orden",
)
async def get_categorias(ctx: ContextoTicketsDep) -> list[CategoriaSalida]:
    categorias = await listar_categorias(RepositorioD1DeTickets(ctx.db))
    return [_categoria_a_salida(c) for c in categorias]


@router.post(
    "/tickets",
    status_code=HTTPStatus.CREATED,
    response_model=TicketSalida,
    summary="Crea un ticket nuevo (solo solicitantes)",
)
async def post_tickets(
    entrada: TicketNuevo,
    ctx: ContextoTicketsDep,
    response: Response,
) -> TicketSalida:
    solicitud = SolicitudDeTicket(
        titulo=entrada.titulo,
        descripcion=entrada.descripcion,
        categoria_id=entrada.categoria_id,
    )
    actor = ActorCreacion(
        solicitante_id=ctx.usuario.id,
        perfil=str(ctx.usuario.perfil),
        ahora=ctx.reloj.ahora(),
    )
    try:
        ticket = await crear_ticket_servicio(RepositorioD1DeTickets(ctx.db), solicitud, actor)
    except PermisoTicketError as error:
        raise HTTPException(status_code=HTTPStatus.FORBIDDEN, detail=str(error)) from error
    except ValidacionTicketError as error:
        raise RequestValidationError(
            [{"loc": ("body", error.campo), "msg": error.mensaje, "type": "value_error"}]
        ) from error

    usuarios = await obtener_resumenes_por_ids(ctx.db, [ticket.solicitante_id])
    response.headers["Location"] = f"/api/tickets/{ticket.id}"
    return _ticket_a_salida(ticket, usuarios)
