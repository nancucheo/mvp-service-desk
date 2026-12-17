"""Repositorio D1 del módulo tickets (ADR-ST-013, ADR-004, ADR-007).

No consulta la tabla `usuario`: solo opera sobre `categoria`, `ticket` y `evento_ticket`.
"""

from dataclasses import replace
from typing import Any

from modulos.tickets.dominio import Categoria, EventoTicket, Ticket, TipoItil
from plataforma.d1 import BaseDeDatos, a_python, formatear_utc


def _a_categoria(fila: dict[str, Any]) -> Categoria:
    return Categoria(
        id=str(fila["id"]),
        nombre=str(fila["nombre"]),
        tipo_itil=TipoItil(str(fila["tipo_itil"])),
        plantilla=str(fila["plantilla"]),
        orden=int(fila["orden"]),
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
