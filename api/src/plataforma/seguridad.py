"""Encabezados de seguridad y correlación X-Request-Id de la API (ADR-ST-010, ADR-009)."""

import re
import uuid
from collections.abc import Awaitable, Callable

from fastapi import FastAPI, Request, Response

ENCABEZADOS_API = {
    "X-Content-Type-Options": "nosniff",
    "Cross-Origin-Resource-Policy": "same-origin",
}
PATRON_REQUEST_ID = re.compile(r"^[A-Za-z0-9_-]{1,64}$")


def _resolver_request_id(request: Request) -> str:
    entrante = request.headers.get("X-Request-Id", "")
    if PATRON_REQUEST_ID.match(entrante):
        return entrante
    return uuid.uuid4().hex


def instalar_encabezados(app: FastAPI) -> None:
    """Agrega encabezados de seguridad y X-Request-Id a toda respuesta de la API."""

    @app.middleware("http")
    async def encabezados(
        request: Request, siguiente: Callable[[Request], Awaitable[Response]]
    ) -> Response:
        request_id = _resolver_request_id(request)
        request.state.request_id = request_id
        respuesta = await siguiente(request)
        respuesta.headers.update(ENCABEZADOS_API)
        respuesta.headers["X-Request-Id"] = request_id
        return respuesta
