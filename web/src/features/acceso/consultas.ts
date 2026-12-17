import { useMutation, useQuery, useQueryClient } from '@tanstack/react-query'
import { ErrorApi, llamarApi } from '../../plataforma/api'
import type { UsuarioDeEjemplo } from './tipos'

export const CLAVE_SESION = ['acceso', 'sesion'] as const
export const CLAVE_USUARIOS = ['acceso', 'usuarios-de-ejemplo'] as const
const STALE_CATALOGO_MS = 5 * 60 * 1000

export function useSesion() {
  return useQuery({
    queryKey: CLAVE_SESION,
    retry: false,
    queryFn: async ({ signal }): Promise<UsuarioDeEjemplo | null> => {
      try {
        return await llamarApi<UsuarioDeEjemplo>('/api/sesion', { signal })
      } catch (error) {
        if (error instanceof ErrorApi && error.status === 401) {
          return null
        }
        throw error
      }
    },
  })
}

export function useUsuariosDeEjemplo() {
  return useQuery({
    queryKey: CLAVE_USUARIOS,
    staleTime: STALE_CATALOGO_MS,
    queryFn: ({ signal }) =>
      llamarApi<UsuarioDeEjemplo[]>('/api/usuarios-de-ejemplo', { signal }),
  })
}

export function useEntrarComo() {
  const queryClient = useQueryClient()
  return useMutation({
    mutationFn: (usuario_id: string) =>
      llamarApi<UsuarioDeEjemplo>('/api/sesion', {
        method: 'POST',
        body: { usuario_id },
      }),
    onSuccess: async (usuario) => {
      queryClient.setQueryData(CLAVE_SESION, usuario)
      await queryClient.invalidateQueries({ queryKey: CLAVE_SESION })
    },
  })
}

export function useSalir() {
  const queryClient = useQueryClient()
  return useMutation({
    mutationFn: () => llamarApi<void>('/api/sesion', { method: 'DELETE' }),
    onSuccess: async () => {
      queryClient.setQueryData(CLAVE_SESION, null)
      await Promise.all([
        queryClient.invalidateQueries({ queryKey: CLAVE_SESION }),
        queryClient.invalidateQueries({ queryKey: ['tickets'] }),
      ])
    },
  })
}
