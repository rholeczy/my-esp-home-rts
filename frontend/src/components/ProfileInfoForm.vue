<script setup lang="ts">
import { ref, watch } from 'vue'
import { ApiError } from '@/api/http'
import { useNotify } from '@/composables/useNotify'
import { useProfile } from '@/composables/useProfile'

const notify = useNotify()
const { profile, update } = useProfile()

const username = ref('')
const email = ref('')
const error = ref('')
const isSaving = ref(false)

watch(
  profile,
  (value) => {
    username.value = value?.username ?? ''
    email.value = value?.email ?? ''
  },
  { immediate: true },
)

function messageFor(failure: unknown) {
  if (failure instanceof ApiError) {
    if (failure.status === 409) return 'This username or email is already used.'
    if (failure.status === 422) return 'Use 3 to 64 letters, digits, dots, dashes or underscores, and a valid email.'
  }
  return 'Unable to save your profile.'
}

async function submit() {
  const changes: { username?: string; email?: string | null } = {}
  const nextEmail = email.value.trim().toLowerCase()

  if (username.value.trim().toLowerCase() !== profile.value?.username) changes.username = username.value.trim()
  if (nextEmail !== (profile.value?.email ?? '')) changes.email = nextEmail || null
  if (!Object.keys(changes).length) return

  isSaving.value = true
  error.value = ''

  try {
    await update(changes)
    notify.success('Profile updated.')
  } catch (failure) {
    error.value = messageFor(failure)
  } finally {
    isSaving.value = false
  }
}
</script>

<template>
  <q-form class="profile-card form-surface" @submit.prevent="submit">
    <h2>Account</h2>
    <label class="field">
      <span class="field-label">Username</span>
      <q-input v-model="username" outlined dense maxlength="64" autocomplete="username"></q-input>
    </label>
    <label class="field">
      <span class="field-label">Email</span>
      <q-input v-model="email" outlined dense type="email" maxlength="254" autocomplete="email" placeholder="you@example.com"></q-input>
    </label>
    <p v-if="error" class="form-error" role="alert">{{ error }}</p>
    <q-btn unelevated no-caps :ripple="false" class="btn-primary profile-save" label="Save" type="submit" :loading="isSaving"></q-btn>
  </q-form>
</template>
