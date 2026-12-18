export type LogLevel = 'info' | 'warning' | 'error'

export type LogEntry = {
  id: number
  created_at: string
  level: LogLevel
  category: string
  message: string
  username: string | null
}

export type LogDay = { date: string; count: number }
