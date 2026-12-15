export interface UserProfile {
  username: string
  email: string | null
  has_avatar: boolean
}

export interface ProfileChanges {
  username?: string
  email?: string | null
}
