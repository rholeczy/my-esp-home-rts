<script setup lang="ts">
import { ref } from 'vue'
import PasswordField from '@/components/PasswordField.vue'
import { ApiError } from '@/api/http'
import { useNotify } from '@/composables/useNotify'
import { useProfile } from '@/composables/useProfile'

const MIN_LENGTH = 12

const notify = useNotify()
const { changePassword } = useProfile()

const current = ref('')
const next = ref('')
const confirmation = ref('')
const error = ref('')
const isSaving = ref(false)

function messageFor(failure: unknown) {
  if (failure instanceof ApiError) {
    if (failure.status === 400) return 'Your current password is incorrect.'
    if (failure.status === 423) return 'Account locked after too many failed attempts.'
  }
  return 'Unable to change your password.'
}

async function submit() {
  if (!current.value || !next.value) {
    error.value = 'Fill in all the fields.'
    return
  }
  if (next.value.length < MIN_LENGTH) {
    error.value = `The new password must have at least ${MIN_LENGTH} characters.`
    return
  }
  if (next.value !== confirmation.value) {
    error.value = 'The new passwords do not match.'
    return
  }

  isSaving.value = true
  error.value = ''

  try {
    await changePassword(current.value, next.value)
    current.value = next.value = confirmation.value = ''
    notify.success('Password updated.')
  } catch (failure) {
    error.value = messageFor(failure)
  } finally {
    isSaving.value = false
  }
}
</script>

<template>
  <q-form class="profile-card form-surface" @submit.prevent="submit">
    <h2>Password</h2>
    <p class="dialog-copy">Use at least 12 characters.</p>
    <label class="field">
      <span class="field-label">Current password</span>
      <PasswordField v-model="current" autocomplete="current-password"></PasswordField>
    </label>
    <label class="field">
      <span class="field-label">New password</span>
      <PasswordField v-model="next" autocomplete="new-password"></PasswordField>
    </label>
    <label class="field">
      <span class="field-label">Confirm new password</span>
      <PasswordField v-model="confirmation" autocomplete="new-password"></PasswordField>
    </label>
    <p v-if="error" class="form-error" role="alert">{{ error }}</p>
    <q-btn unelevated no-caps :ripple="false" class="btn-primary profile-save" label="Update password" type="submit" :loading="isSaving"></q-btn>
  </q-form>
</template>
