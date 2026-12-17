"""Dominio del módulo identidad: perfiles, usuarios y puerto de repositorio."""

from dataclasses import dataclass
from enum import StrEnum
from typing import Protocol


class Perfil(StrEnum):
    """Perfiles del Service Desk (ADR-002)."""

    SOLICITANTE = "solicitante"
    AGENTE = "agente"


@dataclass(frozen=True)
class Usuario:
    """Persona de CoFake que entra al Service Desk."""

    id: str
    nombre: str
    perfil: Perfil


class UsuarioNoEncontradoError(Exception):
    """El identificador de usuario no existe en el catálogo."""

    def __init__(self, usuario_id: str) -> None:
        super().__init__(f"Usuario no encontrado: {usuario_id}")
        self.usuario_id = usuario_id


class RepositorioDeUsuarios(Protocol):
    """Puerto de persistencia para usuarios (ADR-ST-013)."""

    async def listar(self) -> list[Usuario]: ...

    async def obtener(self, usuario_id: str) -> Usuario | None: ...

    async def obtener_por_ids(self, usuario_ids: list[str]) -> dict[str, Usuario]: ...
