export interface UserProfile {
  username: string
  email: string | null
  has_avatar: boolean
  is_admin: boolean
}

export interface ProfileChanges {
  username?: string
  email?: string | null
}
