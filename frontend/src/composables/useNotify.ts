import { useQuasar } from 'quasar'

export function useNotify() {
  const $q = useQuasar()

  return {
    success: (message: string) =>
      $q.notify({ message, icon: 'r_check_circle', classes: 'app-notify app-notify--success' }),
    error: (message: string) =>
      $q.notify({ message, icon: 'r_error_outline', classes: 'app-notify app-notify--error' }),
  }
}
