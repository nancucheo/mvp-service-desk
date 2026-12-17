"""Inicio de sesión para la matriz de permisos (ADR-ST-011, ADR-006)."""

from collections.abc import Callable

import pytest
from playwright.sync_api import APIRequestContext

IniciarSesion = Callable[[APIRequestContext, str], None]


def _entrar_como(contexto: APIRequestContext, persona: str) -> None:
    respuesta = contexto.post("/api/sesion", data={"usuario_id": persona})
    assert respuesta.status == 200, (
        f"No se pudo iniciar sesión como {persona!r}: HTTP {respuesta.status}"
    )


@pytest.fixture
def iniciar_sesion() -> IniciarSesion:
    return _entrar_como
