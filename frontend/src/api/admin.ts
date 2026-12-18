import type { LogDay, LogEntry, LogLevel } from '@/types/log'
import { request } from './http'

export const adminApi = {
  logDays: () => request<LogDay[]>('api/admin/logs/days'),
  logs: (date: string, level?: LogLevel) => {
    const query = new URLSearchParams({ date })
    if (level) query.set('level', level)
    return request<LogEntry[]>(`api/admin/logs?${query}`)
  },
}
