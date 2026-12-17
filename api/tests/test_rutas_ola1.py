"""Pruebas HTTP con TestClient para identidad, tickets y ADR-009 (X-Request-Id y usuario.id)."""

import json
from datetime import UTC, datetime

import pytest
from fastapi.testclient import TestClient

from conftest import BaseSQLite
from plataforma.dependencias import obtener_db, obtener_reloj
from plataforma.reloj import RelojFijo
from principal import crear_app

AHORA = datetime(2026, 12, 1, 12, 0, tzinfo=UTC)


@pytest.fixture
def cliente_con_db(db_sqlite: BaseSQLite) -> TestClient:
    app = crear_app()
    reloj = RelojFijo(AHORA)
    app.dependency_overrides[obtener_db] = lambda: db_sqlite
    app.dependency_overrides[obtener_reloj] = lambda: reloj
    return TestClient(app, raise_server_exceptions=False)


def test_listar_usuarios_y_ciclo_de_sesion(cliente_con_db: TestClient) -> None:
    resp = cliente_con_db.get("/api/usuarios-de-ejemplo")
    assert resp.status_code == 200
    assert "x-request-id" in resp.headers
    assert len(resp.json()) == 6

    sin_sesion = cliente_con_db.get("/api/sesion")
    assert sin_sesion.status_code == 401

    inexistente = cliente_con_db.post("/api/sesion", json={"usuario_id": "nadie"})
    assert inexistente.status_code == 404

    entrar = cliente_con_db.post("/api/sesion", json={"usuario_id": "maria"})
    assert entrar.status_code == 200
    assert entrar.json() == {"id": "maria", "nombre": "María", "perfil": "solicitante"}
    cookie_header = entrar.headers["set-cookie"].lower()
    assert "sd_usuario=maria" in cookie_header
    assert "httponly" in cookie_header
    assert "samesite=strict" in cookie_header
    assert "path=/api" in cookie_header

    actual = cliente_con_db.get("/api/sesion")
    assert actual.status_code == 200
    assert actual.json()["id"] == "maria"

    salir = cliente_con_db.delete("/api/sesion")
    assert salir.status_code == 204
    assert cliente_con_db.get("/api/sesion").status_code == 401


def test_categorias_y_creacion_de_ticket(cliente_con_db: TestClient) -> None:
    assert cliente_con_db.get("/api/categorias").status_code == 401
    assert (
        cliente_con_db.post(
            "/api/tickets",
            json={"titulo": "Hola", "descripcion": "Desc", "categoria_id": "consulta"},
        ).status_code
        == 401
    )

    cliente_con_db.post("/api/sesion", json={"usuario_id": "maria"})
    cats = cliente_con_db.get("/api/categorias")
    assert cats.status_code == 200
    assert len(cats.json()) == 7

    creado = cliente_con_db.post(
        "/api/tickets",
        json={
            "titulo": "  Acceso al ERP  ",
            "descripcion": "  Sistema de remuneraciones  ",
            "categoria_id": "acceso_o_cuenta",
        },
        headers={"X-Request-Id": "req-prueba-123"},
    )
    assert creado.status_code == 201
    assert creado.headers["location"] == "/api/tickets/1"
    assert creado.headers["x-request-id"] == "req-prueba-123"
    cuerpo = creado.json()
    assert cuerpo["id"] == 1
    assert cuerpo["titulo"] == "Acceso al ERP"
    assert cuerpo["estado"] == "abierto"
    assert cuerpo["tipo_itil"] == "solicitud_de_servicio"
    assert cuerpo["solicitante"] == {"id": "maria", "nombre": "María"}
    assert cuerpo["responsable"] is None
    assert cuerpo["creado_en"] == "2026-12-01T12:00:00Z"


def test_errores_403_422_y_correlacion_en_logs(
    cliente_con_db: TestClient, capsys: pytest.CaptureFixture[str]
) -> None:
    cliente_con_db.post("/api/sesion", json={"usuario_id": "pedro"})
    resp_403 = cliente_con_db.post(
        "/api/tickets",
        json={"titulo": "Prueba", "descripcion": "Detalle", "categoria_id": "consulta"},
        headers={"X-Request-Id": "req-agente-403"},
    )
    assert resp_403.status_code == 403
    assert resp_403.headers["x-request-id"] == "req-agente-403"

    lineas = [json.loads(linea) for linea in capsys.readouterr().out.splitlines() if linea.strip()]
    ultimo = lineas[-1]
    assert ultimo["request.id"] == "req-agente-403"
    assert ultimo["usuario.id"] == "pedro"
    assert ultimo["http.response.status_code"] == 403

    cliente_con_db.post("/api/sesion", json={"usuario_id": "maria"})
    resp_cat = cliente_con_db.post(
        "/api/tickets",
        json={"titulo": "Hola", "descripcion": "Desc", "categoria_id": "impresoras"},
    )
    assert resp_cat.status_code == 422
    assert any("categoria_id" in e["campo"] for e in resp_cat.json()["errores"])

    resp_extra = cliente_con_db.post(
        "/api/tickets",
        json={
            "titulo": "Hola",
            "descripcion": "Desc",
            "categoria_id": "consulta",
            "prioridad": "alta",
        },
    )
    assert resp_extra.status_code == 422
