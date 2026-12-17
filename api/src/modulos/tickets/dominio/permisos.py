"""Reglas de permisos del dominio de tickets (ADR-003).

Vive en un solo lugar, en Python puro, sin importar `modulos.identidad`.
"""

PERFIL_SOLICITANTE = "solicitante"


def puede_crear(perfil: str) -> bool:
    """Solo un solicitante puede ejecutar la acción Crear (ADR-003)."""
    return perfil == PERFIL_SOLICITANTE
