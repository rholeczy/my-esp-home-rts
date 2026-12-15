import type { ProfileChanges, UserProfile } from '@/types/user'
import { jsonBody, request, requestBlob } from './http'

export const profileApi = {
  get: () => request<UserProfile>('api/me'),
  update: (changes: ProfileChanges) => request<UserProfile>('api/me', jsonBody('PATCH', changes)),
  changePassword: (currentPassword: string, newPassword: string) =>
    request('api/me/password', jsonBody('PUT', { current_password: currentPassword, new_password: newPassword })),
  avatar: () => requestBlob('api/me/avatar'),
  uploadAvatar: (file: File) =>
    request<UserProfile>('api/me/avatar', { method: 'PUT', headers: { 'Content-Type': file.type }, body: file }),
  removeAvatar: () => request<UserProfile>('api/me/avatar', { method: 'DELETE' }),
}
