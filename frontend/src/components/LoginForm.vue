<script setup lang="ts">
import { ref } from 'vue'
import PasswordField from '@/components/PasswordField.vue'
import { ApiError } from '@/api/http'
import { useAuth } from '@/composables/useAuth'

const { login } = useAuth()

const username = ref('')
const password = ref('')
const error = ref('')
const isLoading = ref(false)

function messageFor(failure: unknown) {
  if (failure instanceof ApiError) {
    if (failure.status === 401) return 'Invalid credentials.'
    if (failure.status === 423) return 'This account is locked after too many failed attempts.'
  }
  return 'Unable to sign in. Please try again.'
}

async function submit() {
  if (!username.value.trim() || !password.value) {
    error.value = 'Enter your username or email and your password.'
    return
  }

  isLoading.value = true
  error.value = ''

  try {
    await login(username.value, password.value)
  } catch (failure) {
    error.value = messageFor(failure)
    password.value = ''
  } finally {
    isLoading.value = false
  }
}
</script>

<template>
  <main class="login-page">
    <q-form class="login-card" @submit.prevent="submit">
      <img class="brand-mark" src="@/assets/app-icon.png" alt="" width="52" height="52">
      <h1>Sign in</h1>
      <p class="subtitle">Sign in to control your shutters.</p>

      <div class="login-fields form-surface">
        <label class="field">
          <span class="field-label">Username or email</span>
          <q-input v-model="username" outlined dense autofocus autocomplete="username" maxlength="254" :disable="isLoading"></q-input>
        </label>
        <label class="field">
          <span class="field-label">Password</span>
          <PasswordField v-model="password" autocomplete="current-password" :disable="isLoading"></PasswordField>
        </label>
        <p v-if="error" class="form-error" role="alert">{{ error }}</p>
      </div>

      <q-btn unelevated no-caps :ripple="false" class="btn-primary login-submit" label="Sign in" type="submit" :loading="isLoading"></q-btn>
    </q-form>
  </main>
</template>
