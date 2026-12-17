/**
 * Cliente HTTP único para la API del Service Desk (ADR-ST-010, ADR-ST-016).
 * Envía cookies del mismo origen y convierte respuestas Problem Details (RFC 9457) en ErrorApi.
 */

export interface ErrorDeCampo {
  campo: string
  mensaje: string
}

interface ProblemaRfc9457 {
  type?: string
  title?: string
  status?: number
  detail?: string
  instance?: string
  errores?: ErrorDeCampo[]
}

export class ErrorApi extends Error {
  readonly status: number
  readonly type: string
  readonly title: string
  readonly detail: string
  readonly instance: string
  readonly errores: ErrorDeCampo[]

  constructor(status: number, problema: ProblemaRfc9457) {
    const detail = problema.detail ?? 'Ocurrió un error al comunicarse con el servidor.'
    super(detail)
    this.name = 'ErrorApi'
    this.status = status
    this.type = problema.type ?? 'about:blank'
    this.title = problema.title ?? `Error ${status}`
    this.detail = detail
    this.instance = problema.instance ?? ''
    this.errores = problema.errores ?? []
  }
}

export interface OpcionesApi {
  method?: 'GET' | 'POST' | 'PUT' | 'PATCH' | 'DELETE'
  body?: unknown
  signal?: AbortSignal
}

export async function llamarApi<T>(ruta: string, opciones: OpcionesApi = {}): Promise<T> {
  const headers: Record<string, string> = {}
  let body: string | undefined

  if (opciones.body !== undefined) {
    headers['Content-Type'] = 'application/json'
    body = JSON.stringify(opciones.body)
  }

  const respuesta = await fetch(ruta, {
    method: opciones.method ?? 'GET',
    credentials: 'same-origin',
    headers,
    body,
    signal: opciones.signal,
  })

  if (respuesta.status === 204) {
    return undefined as T
  }

  if (!respuesta.ok) {
    let problema: ProblemaRfc9457 = {}
    const contentType = respuesta.headers.get('content-type') ?? ''
    if (contentType.includes('json')) {
      problema = (await respuesta.json()) as ProblemaRfc9457
    }
    throw new ErrorApi(respuesta.status, problema)
  }

  return (await respuesta.json()) as T
}
