import { request } from './http'

export const deviceApi = {
  isConnected: async () => Boolean((await request<{ device_connected: boolean }>('api/health')).device_connected),
}
