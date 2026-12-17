"""Pruebas de Ola 3: Tomar un ticket (F-07) y Mis tickets (F-03)."""

from datetime import UTC, datetime

import pytest
from fastapi.testclient import TestClient

from conftest import BaseSQLite
from plataforma.dependencias import obtener_db, obtener_reloj
from plataforma.reloj import RelojFijo
from principal import crear_app

AHORA = datetime(2026, 12, 1, 12, 0, tzinfo=UTC)


@pytest.fixture
def cliente_ola3(db_sqlite: BaseSQLite) -> TestClient:
    app = crear_app()
    reloj = RelojFijo(AHORA)
    app.dependency_overrides[obtener_db] = lambda: db_sqlite
    app.dependency_overrides[obtener_reloj] = lambda: reloj
    return TestClient(app, raise_server_exceptions=False)


def test_tomar_ticket_y_mis_tickets(cliente_ola3: TestClient) -> None:
    assert cliente_ola3.get("/api/mis-tickets").status_code == 401
    assert cliente_ola3.post("/api/tickets/1/tomar").status_code == 401

    cliente_ola3.post("/api/sesion", json={"usuario_id": "maria"})
    t_maria = cliente_ola3.post(
        "/api/tickets",
        json={"titulo": "Falla VPN", "descripcion": "No conecta", "categoria_id": "consulta"},
    ).json()["id"]
    assert cliente_ola3.post(f"/api/tickets/{t_maria}/tomar").status_code == 403

    cliente_ola3.post("/api/sesion", json={"usuario_id": "jorge"})
    cliente_ola3.post(
        "/api/tickets",
        json={"titulo": "Monitor", "descripcion": "No prende", "categoria_id": "consulta"},
    )

    cliente_ola3.post("/api/sesion", json={"usuario_id": "pedro"})
    assert cliente_ola3.get("/api/mis-tickets").status_code == 403
    assert cliente_ola3.post("/api/tickets/999/tomar").status_code == 404

    tomado = cliente_ola3.post(f"/api/tickets/{t_maria}/tomar")
    assert tomado.status_code == 200
    assert tomado.json()["estado"] == "en_progreso"
    assert tomado.json()["responsable"] == {"id": "pedro", "nombre": "Pedro"}

    # Segundo intento sobre el mismo ticket debe responder 409 Conflict
    cliente_ola3.post("/api/sesion", json={"usuario_id": "ana"})
    assert cliente_ola3.post(f"/api/tickets/{t_maria}/tomar").status_code == 409

    # María ve solo su ticket y ya aparece En progreso con responsable Pedro
    cliente_ola3.post("/api/sesion", json={"usuario_id": "maria"})
    mios = cliente_ola3.get("/api/mis-tickets")
    assert mios.status_code == 200
    assert len(mios.json()) == 1
    assert mios.json()[0]["id"] == t_maria
    assert mios.json()[0]["estado"] == "en_progreso"
    assert mios.json()[0]["responsable"] == {"id": "pedro", "nombre": "Pedro"}
