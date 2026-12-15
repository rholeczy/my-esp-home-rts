import { ref } from 'vue'
import { profileApi } from '@/api/profile'
import type { ProfileChanges, UserProfile } from '@/types/user'

// Shared by the header and the profile dialog.
const profile = ref<UserProfile | null>(null)
const avatarUrl = ref('')

function revokeAvatar() {
  if (avatarUrl.value) URL.revokeObjectURL(avatarUrl.value)
  avatarUrl.value = ''
}

async function refreshAvatar() {
  revokeAvatar()
  if (!profile.value?.has_avatar) return
  try {
    avatarUrl.value = URL.createObjectURL(await profileApi.avatar())
  } catch {
    // The initial is shown instead.
  }
}

async function apply(updated: UserProfile) {
  const avatarChanged = updated.has_avatar !== profile.value?.has_avatar
  profile.value = updated
  if (avatarChanged) await refreshAvatar()
}

export function useProfile() {
  async function load() {
    profile.value = await profileApi.get()
    await refreshAvatar()
  }

  function clear() {
    profile.value = null
    revokeAvatar()
  }

  return {
    profile,
    avatarUrl,
    load,
    clear,
    update: async (changes: ProfileChanges) => apply(await profileApi.update(changes)),
    changePassword: profileApi.changePassword,
    uploadAvatar: async (file: File) => {
      await profileApi.uploadAvatar(file)
      // The same flag value can hide a new picture, so always reload it.
      profile.value = await profileApi.get()
      await refreshAvatar()
    },
    removeAvatar: async () => apply(await profileApi.removeAvatar()),
  }
}
