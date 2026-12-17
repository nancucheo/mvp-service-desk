"""Rutas HTTP y dependencia de sesión simulada del módulo identidad (ADR-006, ADR-009)."""

from http import HTTPStatus
from typing import Annotated

from fastapi import APIRouter, Cookie, Depends, HTTPException, Request, Response
from pydantic import BaseModel, ConfigDict, StringConstraints

from modulos.identidad.dominio import Perfil, Usuario, UsuarioNoEncontradoError
from modulos.identidad.repositorio import RepositorioD1DeUsuarios
from modulos.identidad.servicio import (
    entrar_como,
    listar_usuarios,
    obtener_usuario_actual,
)
from plataforma.dependencias import BaseDeDatosDep
from plataforma.errores import respuestas_problema

COOKIE_USUARIO = "sd_usuario"
RUTA_COOKIE = "/api"
LARGO_MAX_USUARIO_ID = 32

router = APIRouter(prefix="/api", tags=["identidad"])


class UsuarioDeEjemplo(BaseModel):
    """Usuario de ejemplo de CoFake."""

    id: str
    nombre: str
    perfil: Perfil


class UsuarioResumen(BaseModel):
    """Resumen público de un usuario para respuestas de otros módulos."""

    id: str
    nombre: str


class EntrarComo(BaseModel):
    """Entrada para iniciar sesión simulada sin contraseña."""

    model_config = ConfigDict(extra="forbid")

    usuario_id: Annotated[
        str,
        StringConstraints(strip_whitespace=True, min_length=1, max_length=LARGO_MAX_USUARIO_ID),
    ]


async def obtener_usuario_actual_dep(
    request: Request,
    db: BaseDeDatosDep,
    sd_usuario: Annotated[str | None, Cookie()] = None,
) -> Usuario:
    """Resuelve la cookie `sd_usuario` contra D1 y registra `usuario_id` en `request.state`."""
    usuario = await obtener_usuario_actual(RepositorioD1DeUsuarios(db), sd_usuario)
    if usuario is None:
        raise HTTPException(
            status_code=HTTPStatus.UNAUTHORIZED,
            detail="Debes elegir un usuario de ejemplo para continuar.",
        )
    request.state.usuario_id = usuario.id
    return usuario


UsuarioActualDep = Annotated[Usuario, Depends(obtener_usuario_actual_dep)]


def _a_salida(usuario: Usuario) -> UsuarioDeEjemplo:
    return UsuarioDeEjemplo(id=usuario.id, nombre=usuario.nombre, perfil=usuario.perfil)


@router.get(
    "/usuarios-de-ejemplo",
    response_model=list[UsuarioDeEjemplo],
    summary="Lista los usuarios de ejemplo de CoFake",
)
async def get_usuarios_de_ejemplo(db: BaseDeDatosDep) -> list[UsuarioDeEjemplo]:
    usuarios = await listar_usuarios(RepositorioD1DeUsuarios(db))
    return [_a_salida(u) for u in usuarios]


@router.post(
    "/sesion",
    response_model=UsuarioDeEjemplo,
    responses=respuestas_problema(HTTPStatus.NOT_FOUND),
    summary="Inicia sesión simulada como un usuario de ejemplo",
)
async def post_sesion(
    entrada: EntrarComo,
    db: BaseDeDatosDep,
    response: Response,
) -> UsuarioDeEjemplo:
    try:
        usuario = await entrar_como(RepositorioD1DeUsuarios(db), entrada.usuario_id)
    except UsuarioNoEncontradoError as error:
        raise HTTPException(
            status_code=HTTPStatus.NOT_FOUND,
            detail="El usuario de ejemplo no existe.",
        ) from error
    response.set_cookie(
        key=COOKIE_USUARIO,
        value=usuario.id,
        path=RUTA_COOKIE,
        httponly=True,
        samesite="strict",
    )
    return _a_salida(usuario)


@router.get(
    "/sesion",
    response_model=UsuarioDeEjemplo,
    responses=respuestas_problema(HTTPStatus.UNAUTHORIZED),
    summary="Devuelve el usuario actual de la sesión",
)
async def get_sesion(usuario: UsuarioActualDep) -> UsuarioDeEjemplo:
    return _a_salida(usuario)


@router.delete(
    "/sesion",
    status_code=HTTPStatus.NO_CONTENT,
    summary="Cierra la sesión simulada borrando la cookie",
)
async def delete_sesion() -> Response:
    respuesta = Response(status_code=HTTPStatus.NO_CONTENT)
    respuesta.delete_cookie(
        key=COOKIE_USUARIO,
        path=RUTA_COOKIE,
        httponly=True,
        samesite="strict",
    )
    return respuesta
