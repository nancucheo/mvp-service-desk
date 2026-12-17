"""Tipos y utilidades del binding de D1 (ADR-ST-013).

D1 no tiene conexiones ni pool: el Worker recibe un binding (`env.DB`) y cada consulta es una
llamada asíncrona. Estos protocolos describen la parte que usa el código, para tipar repositorios y
pruebas.
"""

from collections.abc import Sequence
from datetime import UTC, datetime
from typing import Any, Protocol, Self

MICROSEGUNDOS_POR_MILISEGUNDO = 1000


class Sentencia(Protocol):
    """Sentencia preparada de D1. Sus resultados son objetos de JavaScript (`to_py()`)."""

    def bind(self, *valores: object) -> Self: ...

    async def first(self) -> object: ...

    async def run(self) -> object: ...

    async def all(self) -> object: ...


class BaseDeDatos(Protocol):
    """El binding `env.DB` del Worker."""

    def prepare(self, sql: str) -> Sentencia: ...

    async def batch(self, sentencias: Sequence[Sentencia]) -> object: ...


def a_python(valor: object) -> Any:
    """Convierte objetos JsProxy de D1 a tipos nativos de Python."""
    convertir = getattr(valor, "to_py", None)
    return convertir() if callable(convertir) else valor


def formatear_utc(fecha: datetime) -> str:
    """Formatea una fecha en ISO 8601 UTC con milisegundos y sufijo Z (ADR-ST-014, ADR-007)."""
    utc = fecha.astimezone(UTC)
    ms = utc.microsecond // MICROSEGUNDOS_POR_MILISEGUNDO
    return f"{utc.strftime('%Y-%m-%dT%H:%M:%S')}.{ms:03d}Z"
