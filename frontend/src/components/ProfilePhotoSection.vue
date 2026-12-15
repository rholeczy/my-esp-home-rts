<script setup lang="ts">
import { ref } from 'vue'
import UserAvatar from '@/components/UserAvatar.vue'
import { useNotify } from '@/composables/useNotify'
import { useProfile } from '@/composables/useProfile'
import { ApiError } from '@/api/http'

const MAX_BYTES = 5 * 1024 * 1024

const notify = useNotify()
const { profile, avatarUrl, uploadAvatar, removeAvatar } = useProfile()

const input = ref<HTMLInputElement | null>(null)
const busy = ref(false)

async function run(action: () => Promise<void>, failure: string) {
  busy.value = true
  try {
    await action()
  } catch (error) {
    notify.error(error instanceof ApiError && error.status === 415 ? 'This file is not a valid image.' : failure)
  } finally {
    busy.value = false
  }
}

async function onFile(event: Event) {
  const target = event.target as HTMLInputElement
  const file = target.files?.[0]
  target.value = ''
  if (!file) return

  if (file.size > MAX_BYTES) {
    notify.error('The image must be smaller than 5 MB.')
    return
  }
  await run(() => uploadAvatar(file), 'Unable to upload this photo.')
}
</script>

<template>
  <section v-if="profile" class="profile-card profile-photo">
    <UserAvatar :username="profile.username" :src="avatarUrl" :size="88"></UserAvatar>
    <div class="profile-identity">
      <strong>{{ profile.username }}</strong>
      <span v-if="profile.email">{{ profile.email }}</span>
      <div class="profile-photo-actions">
      <q-btn unelevated no-caps :ripple="false" class="btn-secondary" label="Upload photo" :disable="busy" @click="input?.click()"></q-btn>
      <q-btn v-if="profile.has_avatar" flat no-caps :ripple="false" class="btn-secondary" label="Remove" :disable="busy" @click="run(removeAvatar, 'Unable to remove this photo.')"></q-btn>
      </div>
    </div>
    <input ref="input" type="file" accept="image/*" hidden @change="onFile">
  </section>
</template>
