"""Pruebas de migración 0001 y repositorios contra SQLite STRICT con claves foráneas."""

import sqlite3
from datetime import UTC, datetime

import pytest

from conftest import BaseSQLite
from modulos.identidad.repositorio import RepositorioD1DeUsuarios
from modulos.tickets.dominio import ActorCreacion, SolicitudDeTicket, crear_ticket
from modulos.tickets.repositorio import RepositorioD1DeTickets

AHORA = datetime(2026, 12, 1, 12, 0, tzinfo=UTC)


@pytest.mark.anyio
async def test_repositorio_usuarios_lista_y_obtiene(db_sqlite: BaseSQLite) -> None:
    repo = RepositorioD1DeUsuarios(db_sqlite)

    todos = await repo.listar()
    assert [u.id for u in todos] == ["maria", "jorge", "camila", "pedro", "ana", "patricia"]

    maria = await repo.obtener("maria")
    assert maria is not None and maria.nombre == "María"
    assert await repo.obtener("nadie") is None

    mapa = await repo.obtener_por_ids(["maria", "pedro", "maria"])
    assert set(mapa.keys()) == {"maria", "pedro"}


@pytest.mark.anyio
async def test_repositorio_tickets_crea_ticket_y_evento_atomico(db_sqlite: BaseSQLite) -> None:
    repo = RepositorioD1DeTickets(db_sqlite)

    categorias = await repo.listar_categorias()
    assert len(categorias) == 7
    categoria = await repo.obtener_categoria("acceso_o_cuenta")
    assert categoria is not None

    solicitud = SolicitudDeTicket(
        titulo="Acceso al ERP",
        descripcion="Necesito permiso de consulta",
        categoria_id="acceso_o_cuenta",
    )
    actor = ActorCreacion(solicitante_id="maria", perfil="solicitante", ahora=AHORA)
    ticket, evento = crear_ticket(solicitud, categoria, actor)

    creado = await repo.crear(ticket, evento)
    assert creado.id == 1

    fila_evento = db_sqlite.conn.execute(
        "SELECT ticket_id, actor_id, accion, estado_anterior, estado_nuevo, ocurrido_en "
        "FROM evento_ticket WHERE ticket_id = ?",
        (creado.id,),
    ).fetchone()
    assert fila_evento == (1, "maria", "crear", None, "abierto", "2026-12-01T12:00:00.000Z")


def test_restricciones_base_rechazan_titulo_largo_y_update_evento(db_sqlite: BaseSQLite) -> None:
    with pytest.raises(sqlite3.IntegrityError):
        db_sqlite.conn.execute(
            "INSERT INTO ticket (titulo, descripcion, categoria_id, estado, solicitante_id, "
            "creado_en, actualizado_en) VALUES (?, ?, ?, ?, ?, ?, ?)",
            (
                "a" * 121,
                "desc",
                "consulta",
                "abierto",
                "maria",
                "2026-12-01T12:00:00.000Z",
                "2026-12-01T12:00:00.000Z",
            ),
        )

    db_sqlite.conn.execute(
        "INSERT INTO ticket (titulo, descripcion, categoria_id, estado, solicitante_id, "
        "creado_en, actualizado_en) VALUES (?, ?, ?, ?, ?, ?, ?)",
        (
            "Válido",
            "desc",
            "consulta",
            "abierto",
            "maria",
            "2026-12-01T12:00:00.000Z",
            "2026-12-01T12:00:00.000Z",
        ),
    )
    db_sqlite.conn.execute(
        "INSERT INTO evento_ticket (ticket_id, actor_id, accion, estado_anterior, estado_nuevo, "
        "ocurrido_en) VALUES (1, 'maria', 'crear', NULL, 'abierto', '2026-12-01T12:00:00.000Z')"
    )

    with pytest.raises(sqlite3.IntegrityError, match="evento inmutable"):
        db_sqlite.conn.execute("UPDATE evento_ticket SET nota = 'alterado' WHERE id = 1")

    with pytest.raises(sqlite3.IntegrityError, match="evento inmutable"):
        db_sqlite.conn.execute("DELETE FROM evento_ticket WHERE id = 1")
