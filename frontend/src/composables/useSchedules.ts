import { ref } from 'vue'
import { schedulesApi } from '@/api/schedules'
import type { Schedule, SchedulePayload } from '@/types/schedule'

export function useSchedules() {
  const schedules = ref<Schedule[]>([])
  const isLoading = ref(true)

  function sortByTime() {
    schedules.value.sort((first, second) => first.time.localeCompare(second.time) || first.id - second.id)
  }

  function replace(updated: Schedule) {
    const index = schedules.value.findIndex(({ id }) => id === updated.id)
    if (index !== -1) schedules.value[index] = updated
    sortByTime()
  }

  async function load() {
    isLoading.value = true
    try {
      schedules.value = await schedulesApi.list()
    } finally {
      isLoading.value = false
    }
  }

  async function create(payload: SchedulePayload) {
    const created = await schedulesApi.create(payload)
    schedules.value.push(created)
    sortByTime()
    return created
  }

  async function update(target: Schedule, payload: SchedulePayload) {
    const updated = await schedulesApi.update(target.id, payload)
    replace(updated)
    return updated
  }

  async function setEnabled(target: Schedule, enabled: boolean) {
    replace(await schedulesApi.setEnabled(target.id, enabled))
  }

  async function remove(target: Schedule) {
    await schedulesApi.remove(target.id)
    schedules.value = schedules.value.filter(({ id }) => id !== target.id)
  }

  return { schedules, isLoading, load, create, update, setEnabled, remove }
}
