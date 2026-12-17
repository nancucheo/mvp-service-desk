"""Pruebas unitarias de servicios con repositorios falsos."""

from dataclasses import replace
from datetime import UTC, datetime

import pytest

from modulos.identidad.dominio import Perfil, Usuario, UsuarioNoEncontradoError
from modulos.identidad.servicio import (
    entrar_como,
    listar_usuarios,
    obtener_usuario_actual,
    obtener_usuarios_por_ids,
)
from modulos.tickets.dominio import (
    ActorCreacion,
    Categoria,
    PermisoTicketError,
    ValidacionTicketError,
    EventoTicket,
    SolicitudDeTicket,
    Ticket,
    TipoItil,
)
from modulos.tickets.servicio import crear_ticket_servicio, listar_categorias

AHORA = datetime(2026, 12, 1, 12, 0, tzinfo=UTC)
MARIA = Usuario(id="maria", nombre="María", perfil=Perfil.SOLICITANTE)
PEDRO = Usuario(id="pedro", nombre="Pedro", perfil=Perfil.AGENTE)
CAT_CONSULTA = Categoria(
    id="consulta",
    nombre="Consulta",
    tipo_itil=TipoItil.SOLICITUD_DE_SERVICIO,
    plantilla="Pregunta",
    orden=7,
)


class _RepoUsuariosFalso:
    def __init__(self, usuarios: list[Usuario]) -> None:
        self._usuarios = {u.id: u for u in usuarios}

    async def listar(self) -> list[Usuario]:
        return list(self._usuarios.values())

    async def obtener(self, usuario_id: str) -> Usuario | None:
        return self._usuarios.get(usuario_id)

    async def obtener_por_ids(self, usuario_ids: list[str]) -> dict[str, Usuario]:
        return {uid: self._usuarios[uid] for uid in usuario_ids if uid in self._usuarios}


class _RepoTicketsFalso:
    def __init__(self, categorias: list[Categoria]) -> None:
        self._categorias = {c.id: c for c in categorias}
        self.guardados: list[tuple[Ticket, EventoTicket]] = []

    async def listar_categorias(self) -> list[Categoria]:
        return list(self._categorias.values())

    async def obtener_categoria(self, categoria_id: str) -> Categoria | None:
        return self._categorias.get(categoria_id)

    async def crear(self, ticket: Ticket, evento: EventoTicket) -> Ticket:
        nuevo = replace(ticket, id=len(self.guardados) + 1)
        self.guardados.append((nuevo, evento))
        return nuevo


@pytest.mark.anyio
async def test_servicios_identidad() -> None:
    repo = _RepoUsuariosFalso([MARIA, PEDRO])
    assert len(await listar_usuarios(repo)) == 2
    assert await entrar_como(repo, "maria") == MARIA
    assert await obtener_usuario_actual(repo, "maria") == MARIA
    assert await obtener_usuario_actual(repo, None) is None
    assert await obtener_usuarios_por_ids(repo, ["maria"]) == {"maria": MARIA}

    with pytest.raises(UsuarioNoEncontradoError):
        await entrar_como(repo, "fantasma")


@pytest.mark.anyio
async def test_servicio_tickets_crea_y_rechaza() -> None:
    repo = _RepoTicketsFalso([CAT_CONSULTA])
    assert len(await listar_categorias(repo)) == 1

    solicitud = SolicitudDeTicket(titulo="Duda", descripcion="¿Cómo?", categoria_id="consulta")
    actor_maria = ActorCreacion(solicitante_id="maria", perfil="solicitante", ahora=AHORA)
    creado = await crear_ticket_servicio(repo, solicitud, actor_maria)
    assert creado.id == 1
    assert len(repo.guardados) == 1

    actor_pedro = ActorCreacion(solicitante_id="pedro", perfil="agente", ahora=AHORA)
    with pytest.raises(PermisoTicketError):
        await crear_ticket_servicio(repo, solicitud, actor_pedro)

    invalida = SolicitudDeTicket(titulo="Duda", descripcion="¿Cómo?", categoria_id="inexistente")
    with pytest.raises(ValidacionTicketError):
        await crear_ticket_servicio(repo, invalida, actor_maria)
