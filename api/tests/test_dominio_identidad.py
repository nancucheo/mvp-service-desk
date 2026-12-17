"""Pruebas unitarias del dominio de identidad."""

import pytest

from modulos.identidad.dominio import Perfil, Usuario, UsuarioNoEncontradoError


def test_usuario_es_inmutable() -> None:
    usuario = Usuario(id="maria", nombre="María", perfil=Perfil.SOLICITANTE)
    assert usuario.perfil == "solicitante"
    with pytest.raises(AttributeError):
        usuario.nombre = "Otra"  # type: ignore[misc]


def test_error_usuario_no_encontrado() -> None:
    error = UsuarioNoEncontradoError("desconocido")
    assert error.usuario_id == "desconocido"
    assert "desconocido" in str(error)
