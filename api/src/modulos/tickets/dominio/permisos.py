"""Reglas de permisos del dominio de tickets (ADR-002, ADR-003, ADR-004).

Vive en un solo lugar, en Python puro, sin importar `modulos.identidad`.
"""

PERFIL_SOLICITANTE = "solicitante"
PERFIL_AGENTE = "agente"


def puede_crear(perfil: str) -> bool:
    """Solo un solicitante puede ejecutar la acción Crear (ADR-003)."""
    return perfil == PERFIL_SOLICITANTE


def puede_ver_cola(perfil: str) -> bool:
    """Solo un agente puede consultar la cola completa de tickets (F-06, ADR-002)."""
    return perfil == PERFIL_AGENTE


def puede_ver_mis_tickets(perfil: str) -> bool:
    """Solo un solicitante consulta la vista Mis tickets (F-03, ADR-002)."""
    return perfil == PERFIL_SOLICITANTE


def puede_tomar(perfil: str) -> bool:
    """Cualquier agente puede ejecutar la acción Tomar (F-07, ADR-003)."""
    return perfil == PERFIL_AGENTE


def puede_ver_ticket(perfil: str, usuario_id: str, solicitante_id: str) -> bool:
    """El agente ve cualquier ticket; el solicitante solo los propios (F-04, ADR-004)."""
    if perfil == PERFIL_AGENTE:
        return True
    return perfil == PERFIL_SOLICITANTE and usuario_id == solicitante_id
