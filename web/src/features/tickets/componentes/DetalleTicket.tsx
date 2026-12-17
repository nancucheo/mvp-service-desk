import type { Perfil } from '../../acceso'
import { ErrorApi } from '../../../plataforma/api'
import { useDetalleTicket, useTomarTicket } from '../consultas'
import type { AccionTicket, EstadoTicket, TipoItil } from '../tipos'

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

const ETIQUETA_ACCION: Record<AccionTicket, string> = {
  crear: 'Crear',
  tomar: 'Tomar',
  soltar: 'Soltar',
  reasignar: 'Reasignar',
  resolver: 'Resolver',
  confirmar: 'Confirmar',
  rechazar: 'Rechazar',
  cancelar: 'Cancelar',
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
  ticketId: number
  perfil: Perfil
  alVolver: () => void
}

export function DetalleTicket({ ticketId, perfil, alVolver }: Props) {
  const detalle = useDetalleTicket(ticketId)
  const tomar = useTomarTicket()

  if (detalle.isPending) {
    return <p>Cargando detalle del ticket…</p>
  }

  if (detalle.isError) {
    const err = detalle.error
    return (
      <section className="tarjeta">
        <button type="button" className="boton-enlace" onClick={alVolver}>
          ← Volver
        </button>
        <div role="alert" className="alerta-error">
          <strong>{err instanceof ErrorApi ? err.title : 'Error'}</strong>
          <p>{err.message}</p>
        </div>
      </section>
    )
  }

  const ticket = detalle.data

  return (
    <section className="tarjeta">
      <button type="button" className="boton-enlace" onClick={alVolver}>
        ← Volver
      </button>

      <h2>
        Ticket #{ticket.id} · {ticket.titulo}
      </h2>

      <div className="metadatos-ticket">
        <span className="etiqueta-estado">{ETIQUETA_ESTADO[ticket.estado]}</span>
        <span>{ETIQUETA_TIPO_ITIL[ticket.tipo_itil]}</span>
        <span>Categoría: {ticket.categoria_nombre}</span>
        <span>Solicitante: {ticket.solicitante.nombre}</span>
        <span>Responsable: {ticket.responsable ? ticket.responsable.nombre : 'Sin asignar'}</span>
        <span>Creado: {formatearFecha(ticket.creado_en)}</span>
      </div>

      <div className="descripcion-ticket">
        <h3>Descripción</h3>
        <p>{ticket.descripcion}</p>
      </div>

      {perfil === 'agente' && ticket.estado === 'abierto' && (
        <div className="acciones-detalle">
          <button
            type="button"
            className="boton-primario"
            disabled={tomar.isPending}
            onClick={() => tomar.mutate(ticket.id)}
          >
            {tomar.isPending ? 'Tomando…' : 'Tomar'}
          </button>
          {tomar.isError && <p className="alerta-error">{tomar.error.message}</p>}
        </div>
      )}

      <section aria-label="Historial" className="historial">
        <h3>Historial</h3>
        <ol className="lista-historial">
          {ticket.eventos.map((ev) => (
            <li key={ev.id} className="item-historial">
              <strong>{ETIQUETA_ACCION[ev.accion]}</strong> · {ev.actor.nombre} ·{' '}
              <span className="etiqueta-estado">{ETIQUETA_ESTADO[ev.estado_nuevo]}</span> ·{' '}
              <span className="texto-secundario">{formatearFecha(ev.ocurrido_en)}</span>
              {ev.nota && <p className="nota-evento">{ev.nota}</p>}
            </li>
          ))}
        </ol>
      </section>
    </section>
  )
}
