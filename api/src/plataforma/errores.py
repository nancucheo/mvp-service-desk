"""Errores en formato Problem Details, RFC 9457 (ADR-ST-010).

Ninguna respuesta lleva la causa interna: `instance` identifica la ocurrencia, y la causa queda en
el log con el mismo identificador.
"""

import traceback
import uuid
from dataclasses import dataclass, field
from http import HTTPStatus
from typing import Any

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from starlette.exceptions import HTTPException as StarletteHTTPException

from plataforma.registro import registrar
from plataforma.seguridad import ENCABEZADOS_API

TIPOS: dict[int, tuple[str, str]] = {
    401: ("/problemas/no-autenticado", "No autenticado"),
    403: ("/problemas/sin-permiso", "Sin permiso"),
    404: ("/problemas/no-encontrado", "No encontrado"),
    409: ("/problemas/conflicto", "Conflicto"),
    422: ("/problemas/datos-invalidos", "Datos inválidos"),
    500: ("/problemas/error-interno", "Error interno"),
}
DETALLE_INTERNO = (
    "Ocurrió un error inesperado. Si se repite, informa el identificador de la ocurrencia."
)
CONTENIDO_PROBLEMA: dict[str, Any] = {
    "application/problem+json": {"schema": {"$ref": "#/components/schemas/DetalleDeProblema"}}
}


class ErrorDeCampo(BaseModel):
    """Detalle de un campo inválido en una respuesta 422."""

    campo: str
    mensaje: str


class DetalleDeProblema(BaseModel):
    """Error en formato Problem Details, RFC 9457 (`application/problem+json`)."""

    type: str
    title: str
    status: int
    detail: str
    instance: str
    errores: list[ErrorDeCampo] | None = None


def respuestas_problema(*estados: HTTPStatus) -> dict[int | str, dict[str, Any]]:
    """Declara respuestas de error RFC 9457 (`application/problem+json`) para OpenAPI."""
    resultado: dict[int | str, dict[str, Any]] = {}
    for estado in estados:
        _, titulo = TIPOS.get(int(estado), ("about:blank", estado.phrase))
        resultado[int(estado)] = {"description": titulo, "content": CONTENIDO_PROBLEMA}
    return resultado


@dataclass(frozen=True)
class Problema:
    """Un error para el cliente, con su identificador de ocurrencia."""

    estado: int
    detalle: str
    extensiones: dict[str, Any] = field(default_factory=dict)
    # Encabezados que exige el protocolo, por ejemplo Allow en un 405 o WWW-Authenticate en un 401.
    encabezados: dict[str, str] = field(default_factory=dict)
    ocurrencia: str = field(default_factory=lambda: uuid.uuid4().hex)

    def respuesta(self) -> JSONResponse:
        tipo, titulo = TIPOS.get(self.estado, ("about:blank", HTTPStatus(self.estado).phrase))
        cuerpo = {
            "type": tipo,
            "title": titulo,
            "status": self.estado,
            "detail": self.detalle,
            "instance": f"urn:ocurrencia:{self.ocurrencia}",
            **self.extensiones,
        }
        return JSONResponse(
            cuerpo,
            status_code=self.estado,
            media_type="application/problem+json",
            headers={**self.encabezados, **ENCABEZADOS_API},
        )


def _contexto(request: Request, problema: Problema) -> dict[str, Any]:
    datos: dict[str, Any] = {
        "ocurrencia__id": problema.ocurrencia,
        "http__request__method": request.method,
        "url__path": request.url.path,
        "http__response__status_code": problema.estado,
    }
    request_id = getattr(request.state, "request_id", None)
    if isinstance(request_id, str) and request_id:
        datos["request__id"] = request_id
    usuario_id = getattr(request.state, "usuario_id", None)
    if isinstance(usuario_id, str) and usuario_id:
        datos["usuario__id"] = usuario_id
    return datos


async def _error_http(request: Request, error: Exception) -> JSONResponse:
    if not isinstance(error, StarletteHTTPException):
        return await _error_interno(request, error)
    problema = Problema(error.status_code, str(error.detail), encabezados=dict(error.headers or {}))
    registrar("warn", "error esperado", **_contexto(request, problema))
    return problema.respuesta()


async def _datos_invalidos(request: Request, error: Exception) -> JSONResponse:
    if not isinstance(error, RequestValidationError):
        return await _error_interno(request, error)
    # Solo el campo y el mensaje: nunca el valor recibido.
    errores = [
        {"campo": ".".join(str(parte) for parte in e["loc"]), "mensaje": e["msg"]}
        for e in error.errors()
    ]
    problema = Problema(422, "Revisa los campos indicados en `errores`.", {"errores": errores})
    registrar("warn", "datos inválidos", **_contexto(request, problema))
    return problema.respuesta()


async def _error_interno(request: Request, error: Exception) -> JSONResponse:
    problema = Problema(500, DETALLE_INTERNO)
    registrar(
        "error",
        "excepción no controlada",
        exception__type=type(error).__name__,
        exception__message=str(error),
        exception__stacktrace="".join(traceback.format_exception(error)),
        **_contexto(request, problema),
    )
    return problema.respuesta()


def _normalizar_operacion_openapi(operacion: dict[str, Any]) -> None:
    respuestas = operacion.get("responses")
    if not isinstance(respuestas, dict):
        return
    if "422" in respuestas:
        respuestas["422"] = {"description": "Datos inválidos", "content": CONTENIDO_PROBLEMA}
    if "requestBody" in operacion and "400" not in respuestas:
        respuestas["400"] = {"description": "Bad Request", "content": CONTENIDO_PROBLEMA}


def _normalizar_openapi(esquema: dict[str, Any]) -> dict[str, Any]:
    componentes = esquema.setdefault("components", {})
    esquemas = componentes.setdefault("schemas", {})
    esquema_problema = DetalleDeProblema.model_json_schema(
        ref_template="#/components/schemas/{model}"
    )
    definiciones = esquema_problema.pop("$defs", {})
    esquemas.update(definiciones)
    esquemas["DetalleDeProblema"] = esquema_problema

    for metodos in esquema.get("paths", {}).values():
        if not isinstance(metodos, dict):
            continue
        for operacion in metodos.values():
            if isinstance(operacion, dict):
                _normalizar_operacion_openapi(operacion)
    return esquema


def instalar_manejadores(app: FastAPI) -> None:
    """Registra los manejadores de errores y normaliza los errores RFC 9457 en OpenAPI."""
    app.add_exception_handler(StarletteHTTPException, _error_http)
    app.add_exception_handler(RequestValidationError, _datos_invalidos)
    app.add_exception_handler(Exception, _error_interno)

    openapi_original = app.openapi

    def _openapi_con_problemas() -> dict[str, Any]:
        if app.openapi_schema is not None:
            return app.openapi_schema
        app.openapi_schema = _normalizar_openapi(openapi_original())
        return app.openapi_schema

    app.openapi = _openapi_con_problemas  # type: ignore[method-assign]
