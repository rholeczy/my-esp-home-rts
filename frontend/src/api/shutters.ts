import type { Shutter, ShutterAction, ShutterPayload } from '@/types/shutter'
import { jsonBody, request } from './http'

export const shuttersApi = {
  list: () => request<Shutter[]>('api/shutters'),
  create: (payload: ShutterPayload) => request<Shutter>('api/shutters', jsonBody('POST', payload)),
  update: (id: number, payload: ShutterPayload) =>
    request<Shutter>(`api/shutters/${id}`, jsonBody('PUT', payload)),
  remove: (id: number) => request(`api/shutters/${id}`, { method: 'DELETE' }),
  sendCommand: (id: number, action: ShutterAction) =>
    request(`api/shutters/${id}/${action}`, { method: 'POST' }),
  sendCommandToAll: (action: ShutterAction) => request(`api/shutters/all/${action}`, { method: 'POST' }),
}
