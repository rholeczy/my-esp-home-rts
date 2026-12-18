import { ref } from 'vue'
import { adminApi } from '@/api/admin'
import type { LogDay, LogEntry, LogLevel } from '@/types/log'

export function useLogs() {
  const days = ref<LogDay[]>([])
  const entries = ref<LogEntry[]>([])
  const isLoading = ref(true)

  async function loadDays() {
    days.value = await adminApi.logDays()
  }

  async function loadEntries(date: string, level?: LogLevel) {
    isLoading.value = true
    try {
      entries.value = await adminApi.logs(date, level)
    } finally {
      isLoading.value = false
    }
  }

  return { days, entries, isLoading, loadDays, loadEntries }
}
