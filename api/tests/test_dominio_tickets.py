"""Pruebas unitarias del dominio de tickets (ADR-003, ADR-004, ADR-008)."""

from datetime import UTC, datetime

import pytest

from modulos.tickets.dominio import (
    Accion,
    ActorCreacion,
    Categoria,
    PermisoTicketError,
    ValidacionTicketError,
    Estado,
    LARGO_MAX_DESCRIPCION,
    LARGO_MAX_TITULO,
    SolicitudDeTicket,
    TipoItil,
    crear_ticket,
    puede_crear,
)

AHORA = datetime(2026, 12, 1, 12, 0, tzinfo=UTC)
CATEGORIA_ACCESO = Categoria(
    id="acceso_o_cuenta",
    nombre="Acceso o cuenta",
    tipo_itil=TipoItil.SOLICITUD_DE_SERVICIO,
    plantilla="Sistema, usuario, permiso requerido, jefatura que aprueba",
    orden=4,
)


def test_puede_crear_solo_solicitante() -> None:
    assert puede_crear("solicitante") is True
    assert puede_crear("agente") is False
    assert puede_crear("otro") is False


def test_crear_ticket_valido_recorta_espacios_y_genera_evento() -> None:
    solicitud = SolicitudDeTicket(
        titulo="  Acceso al ERP  ",
        descripcion="  Necesito permiso de lectura  ",
        categoria_id="acceso_o_cuenta",
    )
    actor = ActorCreacion(solicitante_id="maria", perfil="solicitante", ahora=AHORA)

    ticket, evento = crear_ticket(solicitud, CATEGORIA_ACCESO, actor)

    assert ticket.titulo == "Acceso al ERP"
    assert ticket.descripcion == "Necesito permiso de lectura"
    assert ticket.estado == Estado.ABIERTO
    assert ticket.tipo_itil == TipoItil.SOLICITUD_DE_SERVICIO
    assert ticket.responsable_id is None
    assert ticket.solicitante_id == "maria"
    assert ticket.creado_en == AHORA
    assert ticket.actualizado_en == AHORA
    assert evento.accion == Accion.CREAR
    assert evento.estado_anterior is None
    assert evento.estado_nuevo == Estado.ABIERTO
    assert evento.actor_id == "maria"
    assert evento.ocurrido_en == AHORA


def test_agente_no_puede_crear_ticket() -> None:
    solicitud = SolicitudDeTicket(
        titulo="Prueba",
        descripcion="Detalle",
        categoria_id="acceso_o_cuenta",
    )
    actor = ActorCreacion(solicitante_id="pedro", perfil="agente", ahora=AHORA)

    with pytest.raises(PermisoTicketError):
        crear_ticket(solicitud, CATEGORIA_ACCESO, actor)


@pytest.mark.parametrize(
    ("titulo", "descripcion", "campo_esperado"),
    [
        ("", "Descripción válida", "titulo"),
        ("   ", "Descripción válida", "titulo"),
        ("a" * (LARGO_MAX_TITULO + 1), "Descripción válida", "titulo"),
        ("Título válido", "", "descripcion"),
        ("Título válido", "   ", "descripcion"),
        ("Título válido", "a" * (LARGO_MAX_DESCRIPCION + 1), "descripcion"),
    ],
)
def test_rechaza_campos_invalidos(titulo: str, descripcion: str, campo_esperado: str) -> None:
    solicitud = SolicitudDeTicket(
        titulo=titulo, descripcion=descripcion, categoria_id="acceso_o_cuenta"
    )
    actor = ActorCreacion(solicitante_id="maria", perfil="solicitante", ahora=AHORA)

    with pytest.raises(ValidacionTicketError) as exc_info:
        crear_ticket(solicitud, CATEGORIA_ACCESO, actor)

    assert exc_info.value.campo == campo_esperado


def test_rechaza_categoria_inexistente() -> None:
    solicitud = SolicitudDeTicket(
        titulo="Problema", descripcion="No imprime", categoria_id="impresoras"
    )
    actor = ActorCreacion(solicitante_id="maria", perfil="solicitante", ahora=AHORA)

    with pytest.raises(ValidacionTicketError) as exc_info:
        crear_ticket(solicitud, None, actor)

    assert exc_info.value.campo == "categoria_id"
