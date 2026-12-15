import { jsonBody, request } from './http'

interface TokenResponse {
  access_token: string
}

export const authApi = {
  login: async (username: string, password: string) =>
    (await request<TokenResponse>('api/auth/login', jsonBody('POST', { username, password }))).access_token,
}
