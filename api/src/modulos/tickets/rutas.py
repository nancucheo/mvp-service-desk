"""Rutas HTTP del módulo tickets (ADR-003, ADR-004, ADR-007, ADR-008)."""

from dataclasses import dataclass
from http import HTTPStatus
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Path, Response
from fastapi.exceptions import RequestValidationError
from pydantic import AwareDatetime, BaseModel, ConfigDict, StringConstraints

from modulos.identidad import Usuario, UsuarioActualDep, UsuarioResumen, obtener_resumenes_por_ids
from modulos.tickets.dominio import (
    LARGO_MAX_DESCRIPCION,
    LARGO_MAX_TITULO,
    Accion,
    ActorAccion,
    ActorConsulta,
    ActorCreacion,
    Categoria,
    ConflictoDeEstadoError,
    DetalleDeTicket,
    Estado,
    EventoTicket,
    PermisoTicketError,
    SolicitudDeTicket,
    Ticket,
    TicketNoEncontradoError,
    TipoItil,
    ValidacionTicketError,
)
from modulos.tickets.repositorio import RepositorioD1DeTickets
from modulos.tickets.servicio import (
    crear_ticket_servicio,
    listar_categorias,
    listar_cola_servicio,
    listar_mis_tickets_servicio,
    obtener_detalle_servicio,
    tomar_ticket_servicio,
)
from plataforma.d1 import BaseDeDatos
from plataforma.dependencias import BaseDeDatosDep, RelojDep
from plataforma.errores import respuestas_problema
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


class EventoTicketSalida(BaseModel):
    """Evento inmutable del historial de un ticket (ADR-004)."""

    id: int
    accion: Accion
    actor: UsuarioResumen
    estado_anterior: Estado | None
    estado_nuevo: Estado
    responsable_anterior: UsuarioResumen | None
    responsable_nuevo: UsuarioResumen | None
    nota: str | None
    ocurrido_en: AwareDatetime


class TicketDetalleSalida(TicketSalida):
    """Detalle de un ticket con el nombre de categoría y su historial (F-04)."""

    categoria_nombre: str
    eventos: list[EventoTicketSalida]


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


def _evento_a_salida(
    evento: EventoTicket, usuarios: dict[str, UsuarioResumen]
) -> EventoTicketSalida:
    assert evento.id is not None  # noqa: S101 — todo evento leído de D1 tiene id
    resp_ant = usuarios[evento.responsable_anterior_id] if evento.responsable_anterior_id else None
    resp_nvo = usuarios[evento.responsable_nuevo_id] if evento.responsable_nuevo_id else None
    return EventoTicketSalida(
        id=evento.id,
        accion=evento.accion,
        actor=usuarios[evento.actor_id],
        estado_anterior=evento.estado_anterior,
        estado_nuevo=evento.estado_nuevo,
        responsable_anterior=resp_ant,
        responsable_nuevo=resp_nvo,
        nota=evento.nota,
        ocurrido_en=evento.ocurrido_en,
    )


def _ids_usuarios_detalle(detalle: DetalleDeTicket) -> list[str]:
    ids = [detalle.ticket.solicitante_id]
    if detalle.ticket.responsable_id:
        ids.append(detalle.ticket.responsable_id)
    for ev in detalle.eventos:
        ids.append(ev.actor_id)
        if ev.responsable_anterior_id:
            ids.append(ev.responsable_anterior_id)
        if ev.responsable_nuevo_id:
            ids.append(ev.responsable_nuevo_id)
    return ids


@router.get(
    "/categorias",
    response_model=list[CategoriaSalida],
    responses=respuestas_problema(HTTPStatus.UNAUTHORIZED),
    summary="Lista el catálogo de categorías en su orden",
)
async def get_categorias(ctx: ContextoTicketsDep) -> list[CategoriaSalida]:
    categorias = await listar_categorias(RepositorioD1DeTickets(ctx.db))
    return [_categoria_a_salida(c) for c in categorias]


@router.get(
    "/tickets",
    response_model=list[TicketSalida],
    responses=respuestas_problema(HTTPStatus.UNAUTHORIZED, HTTPStatus.FORBIDDEN),
    summary="Lista la cola completa de tickets (solo agentes)",
)
async def get_tickets(ctx: ContextoTicketsDep) -> list[TicketSalida]:
    try:
        tickets = await listar_cola_servicio(
            RepositorioD1DeTickets(ctx.db), str(ctx.usuario.perfil)
        )
    except PermisoTicketError as error:
        raise HTTPException(status_code=HTTPStatus.FORBIDDEN, detail=str(error)) from error

    ids = [t.solicitante_id for t in tickets] + [
        t.responsable_id for t in tickets if t.responsable_id is not None
    ]
    usuarios = await obtener_resumenes_por_ids(ctx.db, ids)
    return [_ticket_a_salida(t, usuarios) for t in tickets]


@router.get(
    "/tickets/{ticket_id}",
    response_model=TicketDetalleSalida,
    responses=respuestas_problema(HTTPStatus.UNAUTHORIZED, HTTPStatus.NOT_FOUND),
    summary="Obtiene el detalle de un ticket y su historial de eventos",
)
async def get_ticket_detalle(
    ticket_id: Annotated[int, Path(ge=1)],
    ctx: ContextoTicketsDep,
) -> TicketDetalleSalida:
    actor = ActorConsulta(usuario_id=ctx.usuario.id, perfil=str(ctx.usuario.perfil))
    try:
        detalle = await obtener_detalle_servicio(RepositorioD1DeTickets(ctx.db), ticket_id, actor)
    except TicketNoEncontradoError as error:
        raise HTTPException(
            status_code=HTTPStatus.NOT_FOUND, detail="El ticket no existe."
        ) from error

    usuarios = await obtener_resumenes_por_ids(ctx.db, _ids_usuarios_detalle(detalle))
    base = _ticket_a_salida(detalle.ticket, usuarios)
    return TicketDetalleSalida(
        **base.model_dump(),
        categoria_nombre=detalle.categoria_nombre,
        eventos=[_evento_a_salida(ev, usuarios) for ev in detalle.eventos],
    )


@router.post(
    "/tickets",
    status_code=HTTPStatus.CREATED,
    response_model=TicketSalida,
    responses=respuestas_problema(HTTPStatus.UNAUTHORIZED, HTTPStatus.FORBIDDEN),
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


@router.get(
    "/mis-tickets",
    response_model=list[TicketSalida],
    responses=respuestas_problema(HTTPStatus.UNAUTHORIZED, HTTPStatus.FORBIDDEN),
    summary="Lista los tickets del solicitante actual",
)
async def get_mis_tickets(ctx: ContextoTicketsDep) -> list[TicketSalida]:
    actor = ActorConsulta(usuario_id=ctx.usuario.id, perfil=str(ctx.usuario.perfil))
    try:
        tickets = await listar_mis_tickets_servicio(RepositorioD1DeTickets(ctx.db), actor)
    except PermisoTicketError as error:
        raise HTTPException(status_code=HTTPStatus.FORBIDDEN, detail=str(error)) from error

    ids = [t.solicitante_id for t in tickets] + [
        t.responsable_id for t in tickets if t.responsable_id is not None
    ]
    usuarios = await obtener_resumenes_por_ids(ctx.db, ids)
    return [_ticket_a_salida(t, usuarios) for t in tickets]


@router.post(
    "/tickets/{ticket_id}/tomar",
    response_model=TicketSalida,
    responses=respuestas_problema(
        HTTPStatus.UNAUTHORIZED,
        HTTPStatus.FORBIDDEN,
        HTTPStatus.NOT_FOUND,
        HTTPStatus.CONFLICT,
    ),
    summary="Toma un ticket Abierto y lo pasa a En progreso (solo agentes)",
)
async def post_tomar_ticket(
    ticket_id: Annotated[int, Path(ge=1)],
    ctx: ContextoTicketsDep,
) -> TicketSalida:
    actor = ActorAccion(
        usuario_id=ctx.usuario.id,
        perfil=str(ctx.usuario.perfil),
        ahora=ctx.reloj.ahora(),
    )
    try:
        ticket = await tomar_ticket_servicio(RepositorioD1DeTickets(ctx.db), ticket_id, actor)
    except PermisoTicketError as error:
        raise HTTPException(status_code=HTTPStatus.FORBIDDEN, detail=str(error)) from error
    except TicketNoEncontradoError as error:
        raise HTTPException(
            status_code=HTTPStatus.NOT_FOUND, detail="El ticket no existe."
        ) from error
    except ConflictoDeEstadoError as error:
        raise HTTPException(status_code=HTTPStatus.CONFLICT, detail=str(error)) from error

    ids = [ticket.solicitante_id]
    if ticket.responsable_id:
        ids.append(ticket.responsable_id)
    usuarios = await obtener_resumenes_por_ids(ctx.db, ids)
    return _ticket_a_salida(ticket, usuarios)
