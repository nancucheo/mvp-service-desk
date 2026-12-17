import { useMutation, useQuery } from '@tanstack/react-query'
import { llamarApi } from '../../plataforma/api'
import type { Categoria, Ticket, TicketNuevo } from './tipos'

export const CLAVE_CATEGORIAS = ['tickets', 'categorias'] as const
const STALE_CATALOGO_MS = 5 * 60 * 1000

export function useCategorias() {
  return useQuery({
    queryKey: CLAVE_CATEGORIAS,
    staleTime: STALE_CATALOGO_MS,
    queryFn: ({ signal }) => llamarApi<Categoria[]>('/api/categorias', { signal }),
  })
}

export function useCrearTicket() {
  return useMutation({
    mutationFn: (datos: TicketNuevo) =>
      llamarApi<Ticket>('/api/tickets', {
        method: 'POST',
        body: datos,
      }),
  })
}
