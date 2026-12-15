<script setup lang="ts">
import { onMounted, watch } from 'vue'
import { useRouter } from 'vue-router'
import LoginForm from '@/components/LoginForm.vue'
import { useAuth } from '@/composables/useAuth'

const { state, restore } = useAuth()

const router = useRouter()

onMounted(restore)

// Start from the home page after the next sign-in.
watch(state, (value) => {
  if (value === 'anonymous') router.replace({ name: 'home' })
})
</script>

<template>
  <div v-if="state === 'checking'" class="auth-checking">
    <q-spinner size="28px" color="primary"></q-spinner>
  </div>
  <RouterView v-else-if="state === 'authenticated'"></RouterView>
  <LoginForm v-else></LoginForm>
</template>
