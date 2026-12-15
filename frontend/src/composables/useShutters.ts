import { ref } from 'vue'
import { shuttersApi } from '@/api/shutters'
import type { Shutter, ShutterPayload } from '@/types/shutter'

export function useShutters() {
  const shutters = ref<Shutter[]>([])
  const isLoading = ref(true)

  function sortById() {
    shutters.value.sort((first, second) => first.id - second.id)
  }

  async function load() {
    isLoading.value = true
    try {
      shutters.value = await shuttersApi.list()
    } finally {
      isLoading.value = false
    }
  }

  async function create(payload: ShutterPayload) {
    const created = await shuttersApi.create(payload)
    shutters.value.push(created)
    sortById()
    return created
  }

  async function update(target: Shutter, payload: ShutterPayload) {
    const updated = await shuttersApi.update(target.id, payload)
    const index = shutters.value.findIndex(({ id }) => id === target.id)
    if (index !== -1) shutters.value[index] = updated
    sortById()
    return updated
  }

  async function remove(target: Shutter) {
    await shuttersApi.remove(target.id)
    shutters.value = shutters.value.filter(({ id }) => id !== target.id)
  }

  return { shutters, isLoading, load, create, update, remove }
}
