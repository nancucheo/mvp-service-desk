import { useSalir } from '../consultas'
import type { UsuarioDeEjemplo } from '../tipos'

interface Props {
  usuario: UsuarioDeEjemplo
}

export function BarraSuperior({ usuario }: Props) {
  const salir = useSalir()
  const etiquetaPerfil = usuario.perfil === 'solicitante' ? 'Solicitante' : 'Agente'

  return (
    <header className="barra-superior">
      <div className="marca">
        <strong>Service Desk</strong>
        <span className="organizacion">CoFake</span>
      </div>
      <div className="usuario-actual">
        <span>{usuario.nombre}</span>
        <span className="etiqueta-estado">{etiquetaPerfil}</span>
        <button
          type="button"
          className="boton-secundario"
          disabled={salir.isPending}
          onClick={() => salir.mutate()}
        >
          Cambiar de usuario
        </button>
      </div>
    </header>
  )
}
