import type { Schedule } from '@/types/schedule'
import type { ShutterAction } from '@/types/shutter'

export const WEEKDAYS = [
  { value: 0, short: 'M', name: 'Monday', abbr: 'Mon' },
  { value: 1, short: 'T', name: 'Tuesday', abbr: 'Tue' },
  { value: 2, short: 'W', name: 'Wednesday', abbr: 'Wed' },
  { value: 3, short: 'T', name: 'Thursday', abbr: 'Thu' },
  { value: 4, short: 'F', name: 'Friday', abbr: 'Fri' },
  { value: 5, short: 'S', name: 'Saturday', abbr: 'Sat' },
  { value: 6, short: 'S', name: 'Sunday', abbr: 'Sun' },
]

export const ACTION_LABELS: Record<Exclude<ShutterAction, 'my'>, string> = {
  up: 'Open',
  down: 'Close',
}

export function describeDays(days: number[]) {
  if (days.length === 0) return 'Once'
  if (days.length === 7) return 'Every day'
  if (days.join() === '0,1,2,3,4') return 'Weekdays'
  if (days.join() === '5,6') return 'Weekends'
  return days.map((day) => WEEKDAYS[day]?.abbr).join(', ')
}

export function describeTargets(schedule: Schedule, names: Map<number, string>) {
  if (schedule.shutter_ids === null) return 'All shutters'
  return schedule.shutter_ids.map((id) => names.get(id) ?? `#${id}`).join(', ')
}
