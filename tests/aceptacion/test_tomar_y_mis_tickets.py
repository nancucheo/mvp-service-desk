"""Pasos de aceptación para tomar-ticket (F-07) y mis-tickets (F-03)."""

from playwright.sync_api import APIResponse, Page, expect
from pytest_bdd import given, parsers, scenarios, then, when

ESPERA_MS = 30_000

scenarios("tomar-y-mis-tickets.feature")


def _crear_como(page: Page, base_url: str, usuario_id: str, titulo: str) -> int:
    page.context.clear_cookies()
    assert page.request.post(base_url + "/api/sesion", data={"usuario_id": usuario_id}).status == 200
    resp = page.request.post(
        base_url + "/api/tickets",
        data={"titulo": titulo, "descripcion": "Detalle de prueba", "categoria_id": "consulta"},
        timeout=ESPERA_MS,
    )
    assert resp.status == 201
    ticket_id = int(resp.json()["id"])
    page.request.delete(base_url + "/api/sesion")
    page.context.clear_cookies()
    return ticket_id


@given(parsers.parse('que María creó el ticket "{titulo_maria}" y Jorge creó "{titulo_jorge}"'))
def maria_y_jorge_crean(page: Page, base_url: str, titulo_maria: str, titulo_jorge: str) -> None:
    _crear_como(page, base_url, "maria", titulo_maria)
    _crear_como(page, base_url, "jorge", titulo_jorge)


@given(
    parsers.parse('que María creó el ticket "{titulo}" y Pedro lo tomó por API'),
    target_fixture="ticket_tomado_id",
)
def maria_crea_y_pedro_toma(page: Page, base_url: str, titulo: str) -> int:
    ticket_id = _crear_como(page, base_url, "maria", titulo)
    assert page.request.post(base_url + "/api/sesion", data={"usuario_id": "pedro"}).status == 200
    resp = page.request.post(f"{base_url}/api/tickets/{ticket_id}/tomar", timeout=ESPERA_MS)
    assert resp.status == 200
    page.request.delete(base_url + "/api/sesion")
    page.context.clear_cookies()
    return ticket_id


@when(parsers.parse('Pedro entra al Service Desk y toma "{titulo}"'))
def pedro_entra_y_toma(page: Page, base_url: str, titulo: str) -> None:
    page.context.clear_cookies()
    page.goto(base_url + "/")
    page.get_by_role("button", name="Pedro").click(timeout=ESPERA_MS)
    fila = page.locator("tr", has_text=titulo).first
    fila.get_by_role("button", name="Tomar").click(timeout=ESPERA_MS)


@when(parsers.parse('Pedro abre el detalle de "{titulo}"'))
def pedro_abre_detalle_tomado(page: Page, titulo: str) -> None:
    fila = page.locator("tr", has_text=titulo).first
    fila.get_by_role("button", name="Ver detalle").click(timeout=ESPERA_MS)


@when("María entra al Service Desk")
def maria_entra_ui(page: Page, base_url: str) -> None:
    page.context.clear_cookies()
    page.goto(base_url + "/")
    page.get_by_role("button", name="María").click(timeout=ESPERA_MS)
    expect(page.get_by_role("region", name="Mis tickets")).to_be_visible(timeout=ESPERA_MS)


@when("Ana intenta tomar ese ticket por API", target_fixture="respuesta_api")
def ana_intenta_tomar(page: Page, base_url: str, ticket_tomado_id: int) -> APIResponse:
    assert page.request.post(base_url + "/api/sesion", data={"usuario_id": "ana"}).status == 200
    return page.request.post(f"{base_url}/api/tickets/{ticket_tomado_id}/tomar", timeout=ESPERA_MS)


@then(parsers.parse('"{titulo}" queda en estado "{estado}" con responsable "{responsable}"'))
def verifica_en_cola_tomado(page: Page, titulo: str, estado: str, responsable: str) -> None:
    fila = page.locator("tr", has_text=titulo).first
    expect(fila).to_contain_text(estado, timeout=ESPERA_MS)
    expect(fila).to_contain_text(responsable, timeout=ESPERA_MS)


@then(parsers.parse('el historial muestra el evento "{accion}" de "{actor}"'))
def verifica_evento_tomar(page: Page, accion: str, actor: str) -> None:
    historial = page.get_by_role("region", name="Historial")
    expect(historial).to_contain_text(accion, timeout=ESPERA_MS)
    expect(historial).to_contain_text(actor, timeout=ESPERA_MS)


@then(
    parsers.parse(
        've "{titulo}" en Mis tickets con estado "{estado}" y responsable "{responsable}"'
    )
)
def verifica_en_mis_tickets(page: Page, titulo: str, estado: str, responsable: str) -> None:
    seccion = page.get_by_role("region", name="Mis tickets")
    fila = seccion.locator("tr", has_text=titulo).first
    expect(fila).to_be_visible(timeout=ESPERA_MS)
    expect(fila).to_contain_text(estado)
    expect(fila).to_contain_text(responsable)


@then(parsers.parse('no ve "{titulo}" en Mis tickets'))
def verifica_no_ve_ajeno(page: Page, titulo: str) -> None:
    seccion = page.get_by_role("region", name="Mis tickets")
    expect(seccion.get_by_text(titulo)).to_have_count(0)


@then("la API responde 409")
def api_responde_409(respuesta_api: APIResponse) -> None:
    assert respuesta_api.status == 409
