import { BarraSuperior, EntrarComo, VistaAgente, useSesion } from './features/acceso'
import { CrearTicket } from './features/tickets'
import { useSaludApi } from './plataforma/salud'

export default function App() {
  const salud = useSaludApi()
  const sesion = useSesion()
  const estado = salud.isPending ? 'cargando' : salud.data?.status === 'pass' ? 'ok' : 'sin conexión'

  return (
    <div className="contenedor">
      {sesion.data && <BarraSuperior usuario={sesion.data} />}

      <main className="contenido">
        {!sesion.data && <h1>Service Desk · CoFake</h1>}

        {sesion.isPending ? (
          <p>Cargando sesión…</p>
        ) : !sesion.data ? (
          <EntrarComo />
        ) : sesion.data.perfil === 'solicitante' ? (
          <CrearTicket />
        ) : (
          <VistaAgente />
        )}
      </main>

      <footer className="pie">
        <p data-testid="estado-api">API: {estado}</p>
      </footer>
    </div>
  )
}
