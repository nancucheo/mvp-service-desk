import type { UsuarioResumen } from '../acceso'

export type TipoItil = 'incidente' | 'solicitud_de_servicio'
export type EstadoTicket =
  | 'abierto'
  | 'en_progreso'
  | 'esperando_confirmacion'
  | 'cerrado'
  | 'cancelado'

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
