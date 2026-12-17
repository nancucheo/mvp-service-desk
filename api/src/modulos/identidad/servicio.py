"""Casos de uso del módulo identidad (ADR-002, ADR-006)."""

from modulos.identidad.dominio import (
    RepositorioDeUsuarios,
    Usuario,
    UsuarioNoEncontradoError,
)


async def listar_usuarios(repo: RepositorioDeUsuarios) -> list[Usuario]:
    """Devuelve los usuarios de ejemplo de CoFake."""
    return await repo.listar()


async def entrar_como(repo: RepositorioDeUsuarios, usuario_id: str) -> Usuario:
    """Valida que el usuario de ejemplo exista para iniciar sesión simulada."""
    usuario = await repo.obtener(usuario_id)
    if usuario is None:
        raise UsuarioNoEncontradoError(usuario_id)
    return usuario


async def obtener_usuario_actual(
    repo: RepositorioDeUsuarios, usuario_id: str | None
) -> Usuario | None:
    """Resuelve el usuario actual desde el identificador de la cookie."""
    if not usuario_id:
        return None
    return await repo.obtener(usuario_id)


async def obtener_usuarios_por_ids(
    repo: RepositorioDeUsuarios, usuario_ids: list[str]
) -> dict[str, Usuario]:
    """Resuelve múltiples usuarios en una sola consulta IN."""
    return await repo.obtener_por_ids(usuario_ids)
