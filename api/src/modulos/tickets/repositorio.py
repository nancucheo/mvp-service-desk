"""Repositorio D1 del módulo tickets (ADR-ST-013, ADR-004, ADR-007).

No consulta la tabla `usuario`: solo opera sobre `categoria`, `ticket` y `evento_ticket`.
"""

from dataclasses import replace
from datetime import datetime
from typing import Any

from modulos.tickets.dominio import (
    Accion,
    Categoria,
    ConflictoDeEstadoError,
    DetalleDeTicket,
    Estado,
    EventoTicket,
    Ticket,
    TipoItil,
)
from plataforma.d1 import BaseDeDatos, a_python, formatear_utc


def _parsear_utc(valor: str) -> datetime:
    return datetime.fromisoformat(valor.replace("Z", "+00:00"))


def _a_categoria(fila: dict[str, Any]) -> Categoria:
    return Categoria(
        id=str(fila["id"]),
        nombre=str(fila["nombre"]),
        tipo_itil=TipoItil(str(fila["tipo_itil"])),
        plantilla=str(fila["plantilla"]),
        orden=int(fila["orden"]),
    )


def _a_ticket(fila: dict[str, Any]) -> Ticket:
    responsable = fila["responsable_id"]
    return Ticket(
        id=int(fila["id"]),
        titulo=str(fila["titulo"]),
        descripcion=str(fila["descripcion"]),
        categoria_id=str(fila["categoria_id"]),
        tipo_itil=TipoItil(str(fila["tipo_itil"])),
        estado=Estado(str(fila["estado"])),
        solicitante_id=str(fila["solicitante_id"]),
        responsable_id=str(responsable) if responsable is not None else None,
        creado_en=_parsear_utc(str(fila["creado_en"])),
        actualizado_en=_parsear_utc(str(fila["actualizado_en"])),
        version=int(fila["version"]),
    )


def _a_evento(fila: dict[str, Any]) -> EventoTicket:
    est_ant = fila["estado_anterior"]
    resp_ant = fila["responsable_anterior_id"]
    resp_nvo = fila["responsable_nuevo_id"]
    nota = fila["nota"]
    return EventoTicket(
        id=int(fila["id"]),
        ticket_id=int(fila["ticket_id"]),
        actor_id=str(fila["actor_id"]),
        accion=Accion(str(fila["accion"])),
        estado_anterior=Estado(str(est_ant)) if est_ant is not None else None,
        estado_nuevo=Estado(str(fila["estado_nuevo"])),
        responsable_anterior_id=str(resp_ant) if resp_ant is not None else None,
        responsable_nuevo_id=str(resp_nvo) if resp_nvo is not None else None,
        nota=str(nota) if nota is not None else None,
        ocurrido_en=_parsear_utc(str(fila["ocurrido_en"])),
    )


class RepositorioD1DeTickets:
    """Accede a las tablas `categoria`, `ticket` y `evento_ticket` en D1."""

    def __init__(self, db: BaseDeDatos) -> None:
        self._db = db

    async def listar_categorias(self) -> list[Categoria]:
        sql = "SELECT id, nombre, tipo_itil, plantilla, orden FROM categoria ORDER BY orden"
        resultado = a_python(await self._db.prepare(sql).all())
        filas: list[dict[str, Any]] = resultado.get("results", []) if resultado else []
        return [_a_categoria(fila) for fila in filas]

    async def obtener_categoria(self, categoria_id: str) -> Categoria | None:
        sql = "SELECT id, nombre, tipo_itil, plantilla, orden FROM categoria WHERE id = ?"
        fila = a_python(await self._db.prepare(sql).bind(categoria_id).first())
        if not fila:
            return None
        return _a_categoria(fila)

    async def crear(self, ticket: Ticket, evento: EventoTicket) -> Ticket:
        """Inserta ticket y evento Crear en una sola escritura atómica con `batch()` (ADR-004)."""
        sql_ticket = (
            "INSERT INTO ticket "
            "(titulo, descripcion, categoria_id, estado, solicitante_id, "
            "responsable_id, creado_en, actualizado_en, version) "
            "VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?) RETURNING id"
        )
        sql_evento = (
            "INSERT INTO evento_ticket "
            "(ticket_id, actor_id, accion, estado_anterior, estado_nuevo, "
            "responsable_anterior_id, responsable_nuevo_id, nota, ocurrido_en) "
            "VALUES (last_insert_rowid(), ?, ?, ?, ?, ?, ?, ?, ?)"
        )
        stmt_ticket = self._db.prepare(sql_ticket).bind(
            ticket.titulo,
            ticket.descripcion,
            ticket.categoria_id,
            str(ticket.estado),
            ticket.solicitante_id,
            ticket.responsable_id,
            formatear_utc(ticket.creado_en),
            formatear_utc(ticket.actualizado_en),
            ticket.version,
        )
        stmt_evento = self._db.prepare(sql_evento).bind(
            evento.actor_id,
            str(evento.accion),
            str(evento.estado_anterior) if evento.estado_anterior is not None else None,
            str(evento.estado_nuevo),
            evento.responsable_anterior_id,
            evento.responsable_nuevo_id,
            evento.nota,
            formatear_utc(evento.ocurrido_en),
        )
        resultados = a_python(await self._db.batch([stmt_ticket, stmt_evento]))
        ticket_id = int(resultados[0]["results"][0]["id"])
        return replace(ticket, id=ticket_id)

    async def listar_tickets(self) -> list[Ticket]:
        """Lista todos los tickets ordenados por estado operativo y antigüedad (F-06)."""
        sql = (
            "SELECT t.id, t.titulo, t.descripcion, t.categoria_id, c.tipo_itil, t.estado, "
            "t.solicitante_id, t.responsable_id, t.creado_en, t.actualizado_en, t.version "
            "FROM ticket t "
            "JOIN categoria c ON c.id = t.categoria_id "
            "ORDER BY CASE t.estado "
            "WHEN 'abierto' THEN 1 "
            "WHEN 'en_progreso' THEN 2 "
            "WHEN 'esperando_confirmacion' THEN 3 "
            "WHEN 'cerrado' THEN 4 "
            "WHEN 'cancelado' THEN 5 "
            "END, t.creado_en ASC, t.id ASC"
        )
        resultado = a_python(await self._db.prepare(sql).all())
        filas: list[dict[str, Any]] = resultado.get("results", []) if resultado else []
        return [_a_ticket(fila) for fila in filas]

    async def obtener_detalle(self, ticket_id: int) -> DetalleDeTicket | None:
        """Obtiene un ticket, el nombre de su categoría y su historial cronológico (F-04)."""
        sql_ticket = (
            "SELECT t.id, t.titulo, t.descripcion, t.categoria_id, c.nombre AS categoria_nombre, "
            "c.tipo_itil, t.estado, t.solicitante_id, t.responsable_id, "
            "t.creado_en, t.actualizado_en, t.version "
            "FROM ticket t "
            "JOIN categoria c ON c.id = t.categoria_id "
            "WHERE t.id = ?"
        )
        fila_ticket = a_python(await self._db.prepare(sql_ticket).bind(ticket_id).first())
        if not fila_ticket:
            return None

        sql_eventos = (
            "SELECT id, ticket_id, actor_id, accion, estado_anterior, estado_nuevo, "
            "responsable_anterior_id, responsable_nuevo_id, nota, ocurrido_en "
            "FROM evento_ticket WHERE ticket_id = ? ORDER BY id ASC"
        )
        res_eventos = a_python(await self._db.prepare(sql_eventos).bind(ticket_id).all())
        filas_ev: list[dict[str, Any]] = res_eventos.get("results", []) if res_eventos else []
        return DetalleDeTicket(
            ticket=_a_ticket(fila_ticket),
            categoria_nombre=str(fila_ticket["categoria_nombre"]),
            eventos=[_a_evento(f) for f in filas_ev],
        )

    async def listar_por_solicitante(self, solicitante_id: str) -> list[Ticket]:
        """Lista los tickets de un solicitante ordenados del más reciente al más antiguo (F-03)."""
        sql = (
            "SELECT t.id, t.titulo, t.descripcion, t.categoria_id, c.tipo_itil, t.estado, "
            "t.solicitante_id, t.responsable_id, t.creado_en, t.actualizado_en, t.version "
            "FROM ticket t "
            "JOIN categoria c ON c.id = t.categoria_id "
            "WHERE t.solicitante_id = ? "
            "ORDER BY t.creado_en DESC, t.id DESC"
        )
        resultado = a_python(await self._db.prepare(sql).bind(solicitante_id).all())
        filas: list[dict[str, Any]] = resultado.get("results", []) if resultado else []
        return [_a_ticket(fila) for fila in filas]

    async def actualizar_con_evento(self, ticket: Ticket, evento: EventoTicket) -> Ticket:
        """Actualiza ticket con control de versión optimista e inserta su evento en un batch()."""
        assert ticket.id is not None  # noqa: S101 — solo se actualizan tickets persistidos
        version_esperada = ticket.version - 1
        sql_update = (
            "UPDATE ticket "
            "SET estado = ?, responsable_id = ?, actualizado_en = ?, version = ? "
            "WHERE id = ? AND version = ? RETURNING id"
        )
        sql_evento = (
            "INSERT INTO evento_ticket "
            "(ticket_id, actor_id, accion, estado_anterior, estado_nuevo, "
            "responsable_anterior_id, responsable_nuevo_id, nota, ocurrido_en) "
            "SELECT ?, ?, ?, ?, ?, ?, ?, ?, ? "
            "FROM ticket WHERE id = ? AND version = ?"
        )
        stmt_update = self._db.prepare(sql_update).bind(
            str(ticket.estado),
            ticket.responsable_id,
            formatear_utc(ticket.actualizado_en),
            ticket.version,
            ticket.id,
            version_esperada,
        )
        stmt_evento = self._db.prepare(sql_evento).bind(
            ticket.id,
            evento.actor_id,
            str(evento.accion),
            str(evento.estado_anterior) if evento.estado_anterior is not None else None,
            str(evento.estado_nuevo),
            evento.responsable_anterior_id,
            evento.responsable_nuevo_id,
            evento.nota,
            formatear_utc(evento.ocurrido_en),
            ticket.id,
            ticket.version,
        )
        resultados = a_python(await self._db.batch([stmt_update, stmt_evento]))
        if not resultados[0].get("results"):
            raise ConflictoDeEstadoError("El ticket fue modificado por otra persona.")
        return ticket
