import { ErrorApi } from '../../../plataforma/api'
import { useMisTickets } from '../consultas'
import type { EstadoTicket } from '../tipos'

const ETIQUETA_ESTADO: Record<EstadoTicket, string> = {
  abierto: 'Abierto',
  en_progreso: 'En progreso',
  esperando_confirmacion: 'Esperando confirmación',
  cerrado: 'Cerrado',
  cancelado: 'Cancelado',
}

interface Props {
  alSeleccionar: (ticketId: number) => void
}

export function MisTickets({ alSeleccionar }: Props) {
  const misTickets = useMisTickets()

  return (
    <section aria-label="Mis tickets" className="tarjeta seccion-espaciada">
      <h2>Mis tickets</h2>

      {misTickets.isPending ? (
        <p>Cargando tus tickets…</p>
      ) : misTickets.isError ? (
        <div role="alert" className="alerta-error">
          <strong>{misTickets.error instanceof ErrorApi ? misTickets.error.title : 'Error'}</strong>
          <p>{misTickets.error.message}</p>
        </div>
      ) : misTickets.data.length === 0 ? (
        <p className="texto-secundario">Todavía no has creado tickets.</p>
      ) : (
        <div className="tabla-contenedor">
          <table className="tabla-cola">
            <thead>
              <tr>
                <th>#</th>
                <th>Título</th>
                <th>Estado</th>
                <th>Responsable</th>
                <th />
              </tr>
            </thead>
            <tbody>
              {misTickets.data.map((ticket) => (
                <tr key={ticket.id}>
                  <td>#{ticket.id}</td>
                  <td>{ticket.titulo}</td>
                  <td>
                    <span className="etiqueta-estado">{ETIQUETA_ESTADO[ticket.estado]}</span>
                  </td>
                  <td>{ticket.responsable ? ticket.responsable.nombre : 'Sin asignar'}</td>
                  <td>
                    <button
                      type="button"
                      className="boton-enlace"
                      onClick={() => alSeleccionar(ticket.id)}
                    >
                      Ver detalle
                    </button>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </section>
  )
}
