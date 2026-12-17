"""Pasos de aceptación para acceso-simulado (F-01)."""

from playwright.sync_api import APIResponse, Page, expect
from pytest_bdd import given, parsers, scenarios, then, when

ESPERA_MS = 30_000

scenarios("acceso-simulado.feature")


@given("que la persona todavía no entró al Service Desk")
def sin_sesion(page: Page) -> None:
    page.context.clear_cookies()


@given("que la persona está en la lista de usuarios de ejemplo")
def en_lista_de_usuarios(page: Page, base_url: str) -> None:
    page.context.clear_cookies()
    page.goto(base_url + "/")
    expect(page.get_by_role("heading", name="Entrar como")).to_be_visible(timeout=ESPERA_MS)


@given(parsers.parse('que la persona entró como "{nombre}"'))
def entro_como(page: Page, base_url: str, nombre: str) -> None:
    page.context.clear_cookies()
    page.goto(base_url + "/")
    page.get_by_role("button", name=nombre).click(timeout=ESPERA_MS)
    expect(page.get_by_text(nombre)).to_be_visible(timeout=ESPERA_MS)


@given("que la persona no eligió ningún usuario de ejemplo")
def sin_usuario_elegido(page: Page) -> None:
    page.context.clear_cookies()


@when("abre el Service Desk")
def abre_service_desk(page: Page, base_url: str) -> None:
    page.goto(base_url + "/")


@when(parsers.parse('elige entrar como "{nombre}"'))
def elige_usuario(page: Page, nombre: str) -> None:
    page.get_by_role("button", name=nombre).click(timeout=ESPERA_MS)


@when("mira el Service Desk")
def mira_service_desk() -> None:
    pass


@when("intenta crear un ticket por la API", target_fixture="respuesta_api")
def intenta_crear_sin_sesion(page: Page, base_url: str) -> APIResponse:
    return page.request.post(
        base_url + "/api/tickets",
        data={
            "titulo": "Sin sesión",
            "descripcion": "Intento sin iniciar sesión",
            "categoria_id": "consulta",
        },
        timeout=ESPERA_MS,
    )


@when(parsers.parse('sale y entra como "{nombre}"'))
def sale_y_entra_como(page: Page, nombre: str) -> None:
    page.get_by_role("button", name="Cambiar de usuario").click(timeout=ESPERA_MS)
    page.get_by_role("button", name=nombre).click(timeout=ESPERA_MS)


@then(parsers.parse('ve a "{u1}", "{u2}" y "{u3}" con perfil solicitante'))
def ve_solicitantes(page: Page, u1: str, u2: str, u3: str) -> None:
    seccion = page.get_by_role("region", name="Solicitantes")
    for nombre in (u1, u2, u3):
        expect(seccion.get_by_role("button", name=nombre)).to_be_visible(timeout=ESPERA_MS)


@then(parsers.parse('ve a "{u1}", "{u2}" y "{u3}" con perfil agente'))
def ve_agentes(page: Page, u1: str, u2: str, u3: str) -> None:
    seccion = page.get_by_role("region", name="Agentes")
    for nombre in (u1, u2, u3):
        expect(seccion.get_by_role("button", name=nombre)).to_be_visible(timeout=ESPERA_MS)


@then("no se le pide contraseña")
def sin_contrasena(page: Page) -> None:
    expect(page.locator('input[type="password"]')).to_have_count(0)


@then(parsers.parse('el Service Desk la reconoce como "{nombre}" con perfil solicitante'))
def reconocida_solicitante(page: Page, nombre: str) -> None:
    expect(page.get_by_text(nombre)).to_be_visible(timeout=ESPERA_MS)
    expect(page.get_by_role("heading", name="Crear ticket")).to_be_visible(timeout=ESPERA_MS)


@then("ve la opción de crear un ticket")
def ve_crear_ticket(page: Page) -> None:
    expect(page.get_by_role("heading", name="Crear ticket")).to_be_visible(timeout=ESPERA_MS)


@then(parsers.parse('ve que entró como "{nombre}"'))
def ve_que_entro_como(page: Page, nombre: str) -> None:
    expect(page.get_by_role("banner").get_by_text(nombre)).to_be_visible(timeout=ESPERA_MS)


@then("ve la vista de agente")
def ve_vista_agente(page: Page) -> None:
    expect(page.get_by_role("heading", name="Vista de agente")).to_be_visible(timeout=ESPERA_MS)


@then("no ve la opción de crear un ticket")
def no_ve_crear_ticket(page: Page) -> None:
    expect(page.get_by_role("heading", name="Crear ticket")).to_have_count(0)


@then("la API responde 401 porque no hay un usuario elegido")
def api_responde_401(respuesta_api: APIResponse) -> None:
    assert respuesta_api.status == 401
    assert respuesta_api.headers["content-type"].startswith("application/problem+json")
