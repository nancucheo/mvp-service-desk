"""Restricciones reutilizables de esquemas HTTP (ADR-008, ADR-ST-010)."""

from pydantic import StringConstraints


def texto_obligatorio(largo_max: int) -> StringConstraints:
    """Texto obligatorio no vacío ni de solo espacios, coherente con OpenAPI (`\\S`)."""
    return StringConstraints(
        strip_whitespace=True,
        min_length=1,
        max_length=largo_max,
        pattern=r"\S",
    )
