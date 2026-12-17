export type Perfil = 'solicitante' | 'agente'

export interface UsuarioDeEjemplo {
  id: string
  nombre: string
  perfil: Perfil
}

export interface UsuarioResumen {
  id: string
  nombre: string
}
