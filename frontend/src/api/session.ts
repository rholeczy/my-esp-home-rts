const STORAGE_KEY = 'my-esp-home-rts.token'

let onExpired: (() => void) | null = null

export const session = {
  getToken: () => localStorage.getItem(STORAGE_KEY),
  setToken: (token: string) => localStorage.setItem(STORAGE_KEY, token),
  clear: () => localStorage.removeItem(STORAGE_KEY),
  // Called when the API rejects a token that was sent (expired, revoked, locked account).
  onExpired: (callback: () => void) => {
    onExpired = callback
  },
  notifyExpired: () => onExpired?.(),
}
