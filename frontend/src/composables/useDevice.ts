import { computed, ref } from 'vue'
import { deviceApi } from '@/api/device'

export function useDevice() {
  // null while the first check is running.
  const connected = ref<boolean | null>(null)

  async function refresh() {
    try {
      connected.value = await deviceApi.isConnected()
    } catch {
      connected.value = false
    }
  }

  return { connected, refresh }
}

export function useDeviceStatus(connected: () => boolean | null) {
  const label = computed(() => {
    const value = connected()
    if (value === null) return 'Checking device…'
    return value ? 'Device online' : 'Device offline'
  })

  const state = computed(() => {
    const value = connected()
    if (value === null) return ''
    return value ? 'online' : 'offline'
  })

  return { label, state }
}
