import { useState } from 'react'
import { BarraSuperior, EntrarComo, useSesion } from './features/acceso'
import { ColaDeTickets, CrearTicket, DetalleTicket, MisTickets } from './features/tickets'
import { useSaludApi } from './plataforma/salud'

export default function App() {
  const salud = useSaludApi()
  const sesion = useSesion()
  const [seleccion, setSeleccion] = useState<{ usuarioId: string; ticketId: number } | null>(null)
  const estado = salud.isPending ? 'cargando' : salud.data?.status === 'pass' ? 'ok' : 'sin conexión'

  const usuarioActual = sesion.data ?? null
  const ticketSeleccionadoId =
    usuarioActual && seleccion && seleccion.usuarioId === usuarioActual.id
      ? seleccion.ticketId
      : null

  function abrirDetalle(ticketId: number) {
    if (usuarioActual) {
      setSeleccion({ usuarioId: usuarioActual.id, ticketId })
    }
  }

  return (
    <div className="contenedor">
      {usuarioActual && <BarraSuperior usuario={usuarioActual} />}

      <main className="contenido">
        {!usuarioActual && <h1>Service Desk · CoFake</h1>}

        {sesion.isPending ? (
          <p>Cargando sesión…</p>
        ) : !usuarioActual ? (
          <EntrarComo />
        ) : ticketSeleccionadoId !== null ? (
          <DetalleTicket
            ticketId={ticketSeleccionadoId}
            perfil={usuarioActual.perfil}
            alVolver={() => setSeleccion(null)}
          />
        ) : usuarioActual.perfil === 'solicitante' ? (
          <>
            <CrearTicket alVerDetalle={abrirDetalle} />
            <MisTickets alSeleccionar={abrirDetalle} />
          </>
        ) : (
          <section className="tarjeta">
            <h2>Vista de agente</h2>
            <ColaDeTickets alSeleccionar={abrirDetalle} />
          </section>
        )}
      </main>

      <footer className="pie">
        <p data-testid="estado-api">API: {estado}</p>
      </footer>
    </div>
  )
}
