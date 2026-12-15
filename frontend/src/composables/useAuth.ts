import { ref } from 'vue'
import { ApiError } from '@/api/http'
import { authApi } from '@/api/auth'
import { session } from '@/api/session'
import { useProfile } from '@/composables/useProfile'

export type AuthState = 'checking' | 'anonymous' | 'authenticated'

// Shared by every component that calls useAuth().
const state = ref<AuthState>(session.getToken() ? 'checking' : 'anonymous')
const profile = useProfile()

function signOut() {
  session.clear()
  profile.clear()
  state.value = 'anonymous'
}

session.onExpired(signOut)

export function useAuth() {
  // Validates the stored token so a stale session goes back to the login form.
  async function restore() {
    if (!session.getToken()) {
      state.value = 'anonymous'
      return
    }

    try {
      await profile.load()
      state.value = 'authenticated'
    } catch (error) {
      if (error instanceof ApiError && error.status === 401) {
        signOut()
      } else {
        // Backend unreachable: keep the token and let the user retry.
        state.value = 'anonymous'
      }
    }
  }

  async function login(name: string, password: string) {
    session.setToken(await authApi.login(name, password))
    await profile.load()
    state.value = 'authenticated'
  }

  return { state, restore, login, logout: signOut }
}
