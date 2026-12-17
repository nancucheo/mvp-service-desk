"""Raíz de composición (ADR-ST-012): une la plataforma con las rutas de cada módulo.

Es el único paquete que importa a la vez `plataforma` y `modulos`. Cada módulo expone su router en
su API pública (`modulos/<modulo>/__init__.py`) y se registra aquí con `include_router` cuando
llega su change de OpenSpec.
"""

from fastapi import FastAPI

from modulos.identidad import router as router_identidad
from modulos.tickets import router as router_tickets
from plataforma.aplicacion import crear_base


def crear_app() -> FastAPI:
    """La app completa: la base de la plataforma más las rutas de los módulos."""
    app = crear_base()
    app.include_router(router_identidad)
    app.include_router(router_tickets)
    return app
