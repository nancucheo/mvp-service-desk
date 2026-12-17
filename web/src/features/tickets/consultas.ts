import { useMutation, useQuery, useQueryClient } from '@tanstack/react-query'
import { llamarApi } from '../../plataforma/api'
import type { Categoria, Ticket, TicketDetalle, TicketNuevo } from './tipos'

export const CLAVE_CATEGORIAS = ['tickets', 'categorias'] as const
export const CLAVE_COLA = ['tickets', 'cola'] as const
const STALE_CATALOGO_MS = 5 * 60 * 1000

export function useCategorias() {
  return useQuery({
    queryKey: CLAVE_CATEGORIAS,
    staleTime: STALE_CATALOGO_MS,
    queryFn: ({ signal }) => llamarApi<Categoria[]>('/api/categorias', { signal }),
  })
}

export function useColaDeTickets() {
  return useQuery({
    queryKey: CLAVE_COLA,
    queryFn: ({ signal }) => llamarApi<Ticket[]>('/api/tickets', { signal }),
  })
}

export function useDetalleTicket(ticketId: number) {
  return useQuery({
    queryKey: ['tickets', 'detalle', ticketId] as const,
    queryFn: ({ signal }) => llamarApi<TicketDetalle>(`/api/tickets/${ticketId}`, { signal }),
  })
}

export function useCrearTicket() {
  const queryClient = useQueryClient()
  return useMutation({
    mutationFn: (datos: TicketNuevo) =>
      llamarApi<Ticket>('/api/tickets', {
        method: 'POST',
        body: datos,
      }),
    onSuccess: async () => {
      await queryClient.invalidateQueries({ queryKey: CLAVE_COLA })
    },
  })
}
