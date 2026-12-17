import { useState } from 'react'
import type { FormEvent } from 'react'
import { ErrorApi } from '../../../plataforma/api'
import { useCategorias, useCrearTicket } from '../consultas'
import type { EstadoTicket, Ticket, TipoItil } from '../tipos'

const ETIQUETA_ESTADO: Record<EstadoTicket, string> = {
  abierto: 'Abierto',
  en_progreso: 'En progreso',
  esperando_confirmacion: 'Esperando confirmación',
  cerrado: 'Cerrado',
  cancelado: 'Cancelado',
}

const ETIQUETA_TIPO_ITIL: Record<TipoItil, string> = {
  incidente: 'Incidente',
  solicitud_de_servicio: 'Solicitud de servicio',
}

const FORMATO_FECHA = new Intl.DateTimeFormat('es-CL', {
  timeZone: 'America/Santiago',
  dateStyle: 'short',
  timeStyle: 'short',
})

function formatearFecha(iso: string): string {
  const fecha = new Date(iso)
  return Number.isNaN(fecha.getTime()) ? iso : FORMATO_FECHA.format(fecha)
}

interface Props {
  alVerDetalle?: (ticketId: number) => void
}

export function CrearTicket({ alVerDetalle }: Props) {
  const categorias = useCategorias()
  const crear = useCrearTicket()

  const [categoriaId, setCategoriaId] = useState('')
  const [titulo, setTitulo] = useState('')
  const [descripcion, setDescripcion] = useState('')
  const [ultimaPlantilla, setUltimaPlantilla] = useState('')
  const [ticketCreado, setTicketCreado] = useState<Ticket | null>(null)

  function alCambiarCategoria(nuevaId: string) {
    setCategoriaId(nuevaId)
    const seleccionada = categorias.data?.find((c) => c.id === nuevaId)
    const nuevaPlantilla = seleccionada?.plantilla ?? ''
    if (descripcion.trim() === '' || descripcion === ultimaPlantilla) {
      setDescripcion(nuevaPlantilla)
    }
    setUltimaPlantilla(nuevaPlantilla)
  }

  function alEnviar(evento: FormEvent<HTMLFormElement>) {
    evento.preventDefault()
    crear.mutate(
      { titulo, descripcion, categoria_id: categoriaId },
      {
        onSuccess: (ticket) => {
          setTicketCreado(ticket)
          setTitulo('')
          setDescripcion('')
          setCategoriaId('')
          setUltimaPlantilla('')
        },
      },
    )
  }

  if (categorias.isPending) {
    return <p>Cargando categorías…</p>
  }

  if (categorias.isError) {
    const err = categorias.error
    return (
      <div role="alert" className="alerta-error">
        <strong>{err instanceof ErrorApi ? err.title : 'Error'}</strong>
        <p>{err.message}</p>
      </div>
    )
  }

  const errorApi = crear.error instanceof ErrorApi ? crear.error : null

  return (
    <section className="tarjeta">
      <h2>Crear ticket</h2>

      {ticketCreado && (
        <div
          role="status"
          className="alerta-exito"
          data-creado-en={ticketCreado.creado_en}
        >
          <p>
            <strong>Ticket #{ticketCreado.id} creado</strong> ·{' '}
            <span className="etiqueta-estado">{ETIQUETA_ESTADO[ticketCreado.estado]}</span> ·{' '}
            <span>{ETIQUETA_TIPO_ITIL[ticketCreado.tipo_itil]}</span>
          </p>
          <p className="texto-secundario">
            {ticketCreado.titulo} — Creado el {formatearFecha(ticketCreado.creado_en)}
          </p>
          {alVerDetalle && (
            <button
              type="button"
              className="boton-enlace"
              onClick={() => alVerDetalle(ticketCreado.id)}
            >
              Ver detalle
            </button>
          )}
        </div>
      )}

      {crear.isError && (
        <div role="alert" className="alerta-error">
          <strong>{errorApi ? errorApi.title : 'Error'}</strong>
          <p>{errorApi ? errorApi.detail : crear.error.message}</p>
          {errorApi && errorApi.errores.length > 0 && (
            <ul>
              {errorApi.errores.map((e) => (
                <li key={`${e.campo}-${e.mensaje}`}>
                  <strong>{e.campo}:</strong> {e.mensaje}
                </li>
              ))}
            </ul>
          )}
          {errorApi?.instance && (
            <p className="texto-secundario">Referencia: {errorApi.instance}</p>
          )}
        </div>
      )}

      <form onSubmit={alEnviar} className="formulario">
        <div className="campo">
          <label htmlFor="categoria">Categoría</label>
          <select
            id="categoria"
            value={categoriaId}
            onChange={(e) => alCambiarCategoria(e.target.value)}
            required
          >
            <option value="">Selecciona una categoría</option>
            {categorias.data.map((c) => (
              <option key={c.id} value={c.id}>
                {c.nombre}
              </option>
            ))}
          </select>
        </div>

        <div className="campo">
          <label htmlFor="titulo">Título</label>
          <input
            id="titulo"
            type="text"
            value={titulo}
            onChange={(e) => setTitulo(e.target.value)}
            maxLength={120}
            required
          />
        </div>

        <div className="campo">
          <label htmlFor="descripcion">Descripción</label>
          <textarea
            id="descripcion"
            rows={5}
            value={descripcion}
            onChange={(e) => setDescripcion(e.target.value)}
            maxLength={4000}
            required
          />
        </div>

        <div>
          <button type="submit" className="boton-primario" disabled={crear.isPending}>
            {crear.isPending ? 'Creando…' : 'Crear ticket'}
          </button>
        </div>
      </form>
    </section>
  )
}
