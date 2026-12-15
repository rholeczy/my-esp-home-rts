import { session } from './session'

export class ApiError extends Error {
  readonly status: number

  constructor(status: number) {
    super(`Request failed with status ${status}`)
    this.status = status
  }
}

async function send(url: string, init: RequestInit): Promise<Response> {
  const token = session.getToken()
  const headers = new Headers(init.headers)
  if (token) headers.set('Authorization', `Bearer ${token}`)

  const response = await fetch(url, { ...init, headers })

  if (response.status === 401 && token) session.notifyExpired()
  if (!response.ok) throw new ApiError(response.status)
  return response
}

export async function request<T = void>(url: string, init: RequestInit = {}): Promise<T> {
  const response = await send(url, init)
  if (response.status === 204) return undefined as T
  return (await response.json()) as T
}

export async function requestBlob(url: string): Promise<Blob> {
  return (await send(url, {})).blob()
}

export function jsonBody(method: 'POST' | 'PUT' | 'PATCH', body: unknown): RequestInit {
  return {
    method,
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(body),
  }
}
