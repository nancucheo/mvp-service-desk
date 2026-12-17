"""Repositorio D1 del módulo identidad (ADR-ST-013)."""

from typing import Any

from modulos.identidad.dominio import Perfil, Usuario
from plataforma.d1 import BaseDeDatos, a_python


def _a_usuario(fila: dict[str, Any]) -> Usuario:
    return Usuario(
        id=str(fila["id"]),
        nombre=str(fila["nombre"]),
        perfil=Perfil(str(fila["perfil"])),
    )


class RepositorioD1DeUsuarios:
    """Accede a la tabla `usuario` en D1."""

    def __init__(self, db: BaseDeDatos) -> None:
        self._db = db

    async def listar(self) -> list[Usuario]:
        sql = "SELECT id, nombre, perfil FROM usuario ORDER BY rowid"
        resultado = a_python(await self._db.prepare(sql).all())
        filas: list[dict[str, Any]] = resultado.get("results", []) if resultado else []
        return [_a_usuario(fila) for fila in filas]

    async def obtener(self, usuario_id: str) -> Usuario | None:
        sql = "SELECT id, nombre, perfil FROM usuario WHERE id = ?"
        fila = a_python(await self._db.prepare(sql).bind(usuario_id).first())
        if not fila:
            return None
        return _a_usuario(fila)

    async def obtener_por_ids(self, usuario_ids: list[str]) -> dict[str, Usuario]:
        unicos = list(dict.fromkeys(usuario_ids))
        if not unicos:
            return {}
        marcadores = ", ".join("?" for _ in unicos)
        sql = f"SELECT id, nombre, perfil FROM usuario WHERE id IN ({marcadores})"  # noqa: S608
        resultado = a_python(await self._db.prepare(sql).bind(*unicos).all())
        filas: list[dict[str, Any]] = resultado.get("results", []) if resultado else []
        usuarios = [_a_usuario(fila) for fila in filas]
        return {u.id: u for u in usuarios}
