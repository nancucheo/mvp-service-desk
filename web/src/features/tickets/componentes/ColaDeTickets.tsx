import { ErrorApi } from '../../../plataforma/api'
import { useColaDeTickets, useTomarTicket } from '../consultas'
import type { EstadoTicket, TipoItil } from '../tipos'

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
  alSeleccionar: (ticketId: number) => void
}

export function ColaDeTickets({ alSeleccionar }: Props) {
  const cola = useColaDeTickets()
  const tomar = useTomarTicket()

  if (cola.isPending) {
    return <p>Cargando cola de tickets…</p>
  }

  if (cola.isError) {
    const err = cola.error
    return (
      <div role="alert" className="alerta-error">
        <strong>{err instanceof ErrorApi ? err.title : 'Error'}</strong>
        <p>{err.message}</p>
      </div>
    )
  }

  if (cola.data.length === 0) {
    return <p className="texto-secundario">Todavía no hay tickets en la cola.</p>
  }

  return (
    <div className="tabla-contenedor">
      {tomar.isError && (
        <div role="alert" className="alerta-error">
          <p>{tomar.error.message}</p>
        </div>
      )}
      <table className="tabla-cola">
        <thead>
          <tr>
            <th>#</th>
            <th>Título</th>
            <th>Tipo</th>
            <th>Estado</th>
            <th>Solicitante</th>
            <th>Responsable</th>
            <th>Creado</th>
            <th />
          </tr>
        </thead>
        <tbody>
          {cola.data.map((ticket) => (
            <tr key={ticket.id}>
              <td>#{ticket.id}</td>
              <td>{ticket.titulo}</td>
              <td>{ETIQUETA_TIPO_ITIL[ticket.tipo_itil]}</td>
              <td>
                <span className="etiqueta-estado">{ETIQUETA_ESTADO[ticket.estado]}</span>
              </td>
              <td>{ticket.solicitante.nombre}</td>
              <td>{ticket.responsable ? ticket.responsable.nombre : 'Sin asignar'}</td>
              <td>{formatearFecha(ticket.creado_en)}</td>
              <td>
                <div className="acciones-fila">
                  {ticket.estado === 'abierto' && (
                    <button
                      type="button"
                      className="boton-primario boton-chico"
                      disabled={tomar.isPending}
                      onClick={() => tomar.mutate(ticket.id)}
                    >
                      Tomar
                    </button>
                  )}
                  <button
                    type="button"
                    className="boton-enlace"
                    onClick={() => alSeleccionar(ticket.id)}
                  >
                    Ver detalle
                  </button>
                </div>
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  )
}
