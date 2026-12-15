import type { Schedule, SchedulePayload } from '@/types/schedule'
import { jsonBody, request } from './http'

export type ServerClock = { timezone: string; now: string }

export const schedulesApi = {
  clock: () => request<ServerClock>('api/schedules/clock'),
  list: () => request<Schedule[]>('api/schedules'),
  create: (payload: SchedulePayload) => request<Schedule>('api/schedules', jsonBody('POST', payload)),
  update: (id: number, payload: SchedulePayload) =>
    request<Schedule>(`api/schedules/${id}`, jsonBody('PUT', payload)),
  setEnabled: (id: number, enabled: boolean) =>
    request<Schedule>(`api/schedules/${id}`, jsonBody('PATCH', { enabled })),
  remove: (id: number) => request(`api/schedules/${id}`, { method: 'DELETE' }),
}
