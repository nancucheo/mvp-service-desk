import { ErrorApi } from '../../../plataforma/api'
import { useEntrarComo, useUsuariosDeEjemplo } from '../consultas'

export function EntrarComo() {
  const usuarios = useUsuariosDeEjemplo()
  const entrar = useEntrarComo()

  if (usuarios.isPending) {
    return <p>Cargando usuarios de ejemplo…</p>
  }

  if (usuarios.isError) {
    const err = usuarios.error
    return (
      <div role="alert" className="alerta-error">
        <strong>{err instanceof ErrorApi ? err.title : 'Error'}</strong>
        <p>{err.message}</p>
      </div>
    )
  }

  const solicitantes = usuarios.data.filter((u) => u.perfil === 'solicitante')
  const agentes = usuarios.data.filter((u) => u.perfil === 'agente')

  return (
    <div className="tarjeta">
      <h2>Entrar como</h2>
      <p className="texto-secundario">
        Elige un usuario de ejemplo de CoFake para entrar sin contraseña.
      </p>

      {entrar.isError && (
        <div role="alert" className="alerta-error">
          <p>{entrar.error.message}</p>
        </div>
      )}

      <div className="grilla-perfiles">
        <section aria-label="Solicitantes" className="grupo-perfil">
          <h3>Solicitantes</h3>
          <div className="lista-usuarios">
            {solicitantes.map((u) => (
              <button
                key={u.id}
                type="button"
                className="boton-usuario"
                disabled={entrar.isPending}
                onClick={() => entrar.mutate(u.id)}
              >
                {u.nombre}
              </button>
            ))}
          </div>
        </section>

        <section aria-label="Agentes" className="grupo-perfil">
          <h3>Agentes</h3>
          <div className="lista-usuarios">
            {agentes.map((u) => (
              <button
                key={u.id}
                type="button"
                className="boton-usuario"
                disabled={entrar.isPending}
                onClick={() => entrar.mutate(u.id)}
              >
                {u.nombre}
              </button>
            ))}
          </div>
        </section>
      </div>
    </div>
  )
}
