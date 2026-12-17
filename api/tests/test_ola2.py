"""Pruebas de Ola 2: cola de tickets (F-06) y detalle con historial (F-04)."""

from datetime import UTC, datetime

import pytest
from fastapi.testclient import TestClient

from conftest import BaseSQLite
from modulos.tickets.dominio import puede_ver_cola, puede_ver_ticket
from plataforma.dependencias import obtener_db, obtener_reloj
from plataforma.reloj import RelojFijo
from principal import crear_app

AHORA = datetime(2026, 12, 1, 12, 0, tzinfo=UTC)


@pytest.fixture
def cliente_ola2(db_sqlite: BaseSQLite) -> TestClient:
    app = crear_app()
    reloj = RelojFijo(AHORA)
    app.dependency_overrides[obtener_db] = lambda: db_sqlite
    app.dependency_overrides[obtener_reloj] = lambda: reloj
    return TestClient(app, raise_server_exceptions=False)


def test_permisos_de_lectura_dominio() -> None:
    assert puede_ver_cola("agente") is True
    assert puede_ver_cola("solicitante") is False
    assert puede_ver_ticket("agente", "pedro", "maria") is True
    assert puede_ver_ticket("solicitante", "maria", "maria") is True
    assert puede_ver_ticket("solicitante", "jorge", "maria") is False


def test_cola_y_detalle_por_perfil(cliente_ola2: TestClient) -> None:
    assert cliente_ola2.get("/api/tickets").status_code == 401
    assert cliente_ola2.get("/api/tickets/1").status_code == 401

    cliente_ola2.post("/api/sesion", json={"usuario_id": "maria"})
    assert cliente_ola2.get("/api/tickets").status_code == 403

    creado = cliente_ola2.post(
        "/api/tickets",
        json={
            "titulo": "Acceso al ERP",
            "descripcion": "Permiso de lectura",
            "categoria_id": "acceso_o_cuenta",
        },
    )
    assert creado.status_code == 201
    ticket_id = creado.json()["id"]

    detalle_maria = cliente_ola2.get(f"/api/tickets/{ticket_id}")
    assert detalle_maria.status_code == 200
    cuerpo = detalle_maria.json()
    assert cuerpo["categoria_nombre"] == "Acceso o cuenta"
    assert len(cuerpo["eventos"]) == 1
    assert cuerpo["eventos"][0]["accion"] == "crear"
    assert cuerpo["eventos"][0]["actor"] == {"id": "maria", "nombre": "María"}

    cliente_ola2.post("/api/sesion", json={"usuario_id": "jorge"})
    assert cliente_ola2.get(f"/api/tickets/{ticket_id}").status_code == 404

    cliente_ola2.post("/api/sesion", json={"usuario_id": "pedro"})
    cola = cliente_ola2.get("/api/tickets")
    assert cola.status_code == 200
    assert len(cola.json()) == 1
    assert cola.json()[0]["id"] == ticket_id

    detalle_pedro = cliente_ola2.get(f"/api/tickets/{ticket_id}")
    assert detalle_pedro.status_code == 200
    assert cliente_ola2.get("/api/tickets/999").status_code == 404
