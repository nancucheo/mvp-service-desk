"""Pasos de aceptación para cola-de-tickets (F-06) y detalle-e-historial (F-04)."""

from playwright.sync_api import APIResponse, Page, expect
from pytest_bdd import given, parsers, scenarios, then, when

ESPERA_MS = 30_000

scenarios("cola-y-detalle.feature")


@given(
    parsers.parse('que María creó el ticket "{titulo}" en "{categoria_id}"'),
    target_fixture="ticket_creado_id",
)
def maria_crea_ticket_api(page: Page, base_url: str, titulo: str, categoria_id: str) -> int:
    page.context.clear_cookies()
    assert (
        page.request.post(base_url + "/api/sesion", data={"usuario_id": "maria"}).status == 200
    )
    resp = page.request.post(
        base_url + "/api/tickets",
        data={
            "titulo": titulo,
            "descripcion": "Permiso de consulta en ERP",
            "categoria_id": categoria_id,
        },
        timeout=ESPERA_MS,
    )
    assert resp.status == 201
    ticket_id = int(resp.json()["id"])
    page.request.delete(base_url + "/api/sesion")
    page.context.clear_cookies()
    return ticket_id


@given(parsers.parse('que María entró al Service Desk y creó "{titulo}" en "{categoria}"'))
def maria_crea_ticket_ui(page: Page, base_url: str, titulo: str, categoria: str) -> None:
    page.context.clear_cookies()
    page.goto(base_url + "/")
    page.get_by_role("button", name="María").click(timeout=ESPERA_MS)
    page.get_by_label("Categoría").select_option(label=categoria)
    page.get_by_label("Título").fill(titulo)
    page.get_by_label("Descripción").fill("Pregunta de prueba")
    page.get_by_role("button", name="Crear ticket").click()
    expect(page.get_by_role("status")).to_be_visible(timeout=ESPERA_MS)


@given("que María inició sesión por API")
def maria_sesion_api(page: Page, base_url: str) -> None:
    page.context.clear_cookies()
    assert (
        page.request.post(base_url + "/api/sesion", data={"usuario_id": "maria"}).status == 200
    )


@when("Pedro entra al Service Desk")
def pedro_entra_ui(page: Page, base_url: str) -> None:
    page.context.clear_cookies()
    page.goto(base_url + "/")
    page.get_by_role("button", name="Pedro").click(timeout=ESPERA_MS)
    expect(page.get_by_role("heading", name="Vista de agente")).to_be_visible(timeout=ESPERA_MS)


@when(parsers.parse('Pedro abre el detalle del ticket "{titulo}"'))
def pedro_abre_detalle(page: Page, titulo: str) -> None:
    fila = page.locator("tr", has_text=titulo).first
    fila.get_by_role("button", name="Ver detalle").click(timeout=ESPERA_MS)


@when("María abre el detalle desde la confirmación")
def maria_abre_detalle_confirmacion(page: Page) -> None:
    page.get_by_role("status").get_by_role("button", name="Ver detalle").click(timeout=ESPERA_MS)


@when("Jorge intenta consultar ese ticket por API", target_fixture="respuesta_api")
def jorge_consulta_ticket_ajeno(
    page: Page, base_url: str, ticket_creado_id: int
) -> APIResponse:
    assert (
        page.request.post(base_url + "/api/sesion", data={"usuario_id": "jorge"}).status == 200
    )
    return page.request.get(f"{base_url}/api/tickets/{ticket_creado_id}", timeout=ESPERA_MS)


@when("consulta la cola de tickets por API", target_fixture="respuesta_api")
def consulta_cola_api(page: Page, base_url: str) -> APIResponse:
    return page.request.get(f"{base_url}/api/tickets", timeout=ESPERA_MS)


@then(parsers.parse('ve "{titulo}" en la cola de tickets con responsable "{responsable}"'))
def ve_ticket_en_cola(page: Page, titulo: str, responsable: str) -> None:
    fila = page.locator("tr", has_text=titulo).first
    expect(fila).to_be_visible(timeout=ESPERA_MS)
    expect(fila).to_contain_text(responsable)


@then(parsers.parse('ve la descripción "{descripcion}" y el evento "{accion}" de "{actor}"'))
def ve_detalle_y_evento(page: Page, descripcion: str, accion: str, actor: str) -> None:
    expect(page.get_by_text(descripcion)).to_be_visible(timeout=ESPERA_MS)
    historial = page.get_by_role("region", name="Historial")
    expect(historial).to_be_visible(timeout=ESPERA_MS)
    expect(historial).to_contain_text(accion)
    expect(historial).to_contain_text(actor)


@then("la API responde 404")
def api_responde_404(respuesta_api: APIResponse) -> None:
    assert respuesta_api.status == 404


@then("la API responde 403")
def api_responde_403(respuesta_api: APIResponse) -> None:
    assert respuesta_api.status == 403
