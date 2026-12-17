"""API pública del módulo identidad (ADR-ST-012, ADR-006)."""

from modulos.identidad.dominio import Perfil, Usuario
from modulos.identidad.repositorio import RepositorioD1DeUsuarios
from modulos.identidad.rutas import UsuarioActualDep, UsuarioResumen, router
from modulos.identidad.servicio import obtener_usuarios_por_ids
from plataforma.d1 import BaseDeDatos


async def obtener_resumenes_por_ids(
    db: BaseDeDatos, usuario_ids: list[str]
) -> dict[str, UsuarioResumen]:
    """Resuelve resúmenes de usuarios en una sola consulta IN para otros módulos (ADR-007)."""
    usuarios = await obtener_usuarios_por_ids(RepositorioD1DeUsuarios(db), usuario_ids)
    return {uid: UsuarioResumen(id=u.id, nombre=u.nombre) for uid, u in usuarios.items()}


__all__ = [
    "Perfil",
    "Usuario",
    "UsuarioActualDep",
    "UsuarioResumen",
    "obtener_resumenes_por_ids",
    "router",
]
