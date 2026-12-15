export type ScheduleAction = 'up' | 'down'

export type SchedulePayload = {
  label: string
  // 24-hour "HH:MM".
  time: string
  // Weekdays, Monday = 0. Empty means "once".
  days: number[]
  action: ScheduleAction
  // Null means every shutter.
  shutter_ids: number[] | null
  enabled: boolean
}

export type Schedule = SchedulePayload & { id: number }
