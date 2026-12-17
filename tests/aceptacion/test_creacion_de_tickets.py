"""Pasos de aceptación para creacion-de-tickets (F-02)."""

from playwright.sync_api import APIResponse, Page, expect
from pytest_bdd import given, parsers, scenarios, then, when

ESPERA_MS = 30_000

CATEGORIAS_ESPERADAS = [
    "Falla de equipo",
    "Falla de sistema o aplicación",
    "Red, correo o conectividad",
    "Acceso o cuenta",
    "Equipo nuevo o periférico",
    "Software o licencia",
    "Consulta",
]

scenarios("creacion-de-tickets.feature")


@given(parsers.parse('que el solicitante "{nombre}" entró al Service Desk'))
def solicitante_entro(page: Page, base_url: str, nombre: str) -> None:
    page.context.clear_cookies()
    page.goto(base_url + "/")
    page.get_by_role("button", name=nombre).click(timeout=ESPERA_MS)
    expect(page.get_by_role("heading", name="Crear ticket")).to_be_visible(timeout=ESPERA_MS)


@given(parsers.parse('que el agente "{nombre}" entró al Service Desk por API'))
def agente_entro_api(page: Page, base_url: str, nombre: str) -> None:
    page.context.clear_cookies()
    usuario_id = nombre.lower()
    resp = page.request.post(
        base_url + "/api/sesion",
        data={"usuario_id": usuario_id},
        timeout=ESPERA_MS,
    )
    assert resp.status == 200


@when("revisa las categorías disponibles")
def revisa_categorias(page: Page) -> None:
    expect(page.get_by_label("Categoría")).to_be_visible(timeout=ESPERA_MS)


@when(parsers.parse('elige la categoría "{categoria}"'))
def elige_categoria(page: Page, categoria: str) -> None:
    page.get_by_label("Categoría").select_option(label=categoria)


@when(
    parsers.parse(
        'crea un ticket en "{categoria}" con título "{titulo}" y descripción "{descripcion}"'
    ),
    target_fixture="ultimo_ticket_ui",
)
def crea_ticket_ui(page: Page, categoria: str, titulo: str, descripcion: str) -> dict[str, str]:
    page.get_by_label("Categoría").select_option(label=categoria)
    page.get_by_label("Título").fill(titulo)
    page.get_by_label("Descripción").fill(descripcion)
    page.get_by_role("button", name="Crear ticket").click()
    return {"titulo": titulo}


@when(
    parsers.re(
        r'intenta enviar un ticket por API con título "(?P<titulo>[^"]*)", descripción "(?P<descripcion>[^"]*)" y categoría "(?P<categoria_id>[^"]*)"'
    ),
    target_fixture="respuesta_api",
)
def envia_ticket_api(
    page: Page, base_url: str, titulo: str, descripcion: str, categoria_id: str
) -> APIResponse:
    return page.request.post(
        base_url + "/api/tickets",
        data={
            "titulo": titulo,
            "descripcion": descripcion,
            "categoria_id": categoria_id,
        },
        timeout=ESPERA_MS,
    )


@when(
    "intenta enviar un ticket por API con un título de 121 caracteres",
    target_fixture="respuesta_api",
)
def envia_titulo_largo(page: Page, base_url: str) -> APIResponse:
    return page.request.post(
        base_url + "/api/tickets",
        data={
            "titulo": "a" * 121,
            "descripcion": "Una descripción válida",
            "categoria_id": "consulta",
        },
        timeout=ESPERA_MS,
    )


@when(
    parsers.parse(
        'crea un ticket por API en "{categoria_id}" con título "{titulo}" y descripción "{descripcion}"'
    ),
    target_fixture="respuesta_api",
)
def crea_ticket_api(
    page: Page, base_url: str, categoria_id: str, titulo: str, descripcion: str
) -> APIResponse:
    return page.request.post(
        base_url + "/api/tickets",
        data={
            "titulo": titulo,
            "descripcion": descripcion,
            "categoria_id": categoria_id,
        },
        timeout=ESPERA_MS,
    )


@then("puede elegir las 7 categorías del catálogo")
def ve_siete_categorias(page: Page) -> None:
    opciones = page.get_by_label("Categoría").locator("option").all_text_contents()
    for nombre in CATEGORIAS_ESPERADAS:
        assert nombre in opciones


@then("no se le pide tipo ITIL ni prioridad")
def sin_itil_ni_prioridad(page: Page) -> None:
    expect(page.get_by_label("Tipo ITIL")).to_have_count(0)
    expect(page.get_by_label("Prioridad")).to_have_count(0)


@then(parsers.parse('la descripción se precarga con "{plantilla}"'))
def descripcion_precargada(page: Page, plantilla: str) -> None:
    expect(page.get_by_label("Descripción")).to_have_value(plantilla, timeout=ESPERA_MS)


@then(parsers.parse('puede reemplazar la descripción por "{nuevo_texto}"'))
def puede_reemplazar_descripcion(page: Page, nuevo_texto: str) -> None:
    campo = page.get_by_label("Descripción")
    campo.fill(nuevo_texto)
    expect(campo).to_have_value(nuevo_texto)


@then(parsers.parse('ve la confirmación del ticket en estado "{estado}" con tipo "{tipo_itil}"'))
def ve_confirmacion_ticket(page: Page, estado: str, tipo_itil: str) -> None:
    confirmacion = page.get_by_role("status")
    expect(confirmacion).to_be_visible(timeout=ESPERA_MS)
    expect(confirmacion).to_contain_text(estado)
    expect(confirmacion).to_contain_text(tipo_itil)


@then(parsers.parse('la hora de creación del ticket es "{prefijo_iso}"'))
def verifica_hora_en_confirmacion(page: Page, prefijo_iso: str) -> None:
    # El componente expone la fecha UTC en atributo data-creado-en para verificación determinista.
    confirmacion = page.get_by_role("status")
    creado_en = confirmacion.get_attribute("data-creado-en") or ""
    assert creado_en.startswith(prefijo_iso)


@then(parsers.parse('la API lo rechaza con 422 indicando el campo "{campo}"'))
def api_rechaza_422(respuesta_api: APIResponse, campo: str) -> None:
    assert respuesta_api.status == 422
    cuerpo = respuesta_api.json()
    campos = [e["campo"] for e in cuerpo.get("errores", [])]
    assert any(campo in c for c in campos), f"Esperado {campo} en {campos}"


@then("la API lo rechaza con 403")
def api_rechaza_403(respuesta_api: APIResponse) -> None:
    assert respuesta_api.status == 403


@then(
    parsers.parse(
        'el ticket creado queda en estado "{estado}", sin responsable, con solicitante "{solicitante}" y hora "{prefijo_iso}"'
    )
)
def verifica_ticket_creado_api(
    respuesta_api: APIResponse, estado: str, solicitante: str, prefijo_iso: str
) -> None:
    assert respuesta_api.status == 201
    datos = respuesta_api.json()
    assert datos["estado"] == estado
    assert datos["responsable"] is None
    assert datos["solicitante"]["nombre"] == solicitante
    assert datos["creado_en"].startswith(prefijo_iso)
