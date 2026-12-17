import type { UsuarioResumen } from '../acceso'

export type TipoItil = 'incidente' | 'solicitud_de_servicio'
export type EstadoTicket =
  | 'abierto'
  | 'en_progreso'
  | 'esperando_confirmacion'
  | 'cerrado'
  | 'cancelado'
export type AccionTicket =
  | 'crear'
  | 'tomar'
  | 'soltar'
  | 'reasignar'
  | 'resolver'
  | 'confirmar'
  | 'rechazar'
  | 'cancelar'

export interface Categoria {
  id: string
  nombre: string
  tipo_itil: TipoItil
  plantilla: string
}

export interface TicketNuevo {
  titulo: string
  descripcion: string
  categoria_id: string
}

export interface Ticket {
  id: number
  titulo: string
  descripcion: string
  categoria_id: string
  tipo_itil: TipoItil
  estado: EstadoTicket
  solicitante: UsuarioResumen
  responsable: UsuarioResumen | null
  creado_en: string
  actualizado_en: string
}

export interface EventoTicket {
  id: number
  accion: AccionTicket
  actor: UsuarioResumen
  estado_anterior: EstadoTicket | null
  estado_nuevo: EstadoTicket
  responsable_anterior: UsuarioResumen | null
  responsable_nuevo: UsuarioResumen | null
  nota: string | null
  ocurrido_en: string
}

export interface TicketDetalle extends Ticket {
  categoria_nombre: string
  eventos: EventoTicket[]
}
