<script setup lang="ts">
import { ref, watchEffect } from 'vue'
import { useRouter } from 'vue-router'
import AdminLogsPanel from '@/components/AdminLogsPanel.vue'
import AdminUsersPanel from '@/components/AdminUsersPanel.vue'
import { useProfile } from '@/composables/useProfile'

const router = useRouter()
const { profile } = useProfile()

const tabs = [
  { value: 'logs', label: 'Logs' },
  { value: 'users', label: 'Users' },
] as const
const tab = ref<(typeof tabs)[number]['value']>('logs')

// The API refuses non-admins anyway; this only avoids showing an empty page.
watchEffect(() => {
  if (profile.value && !profile.value.is_admin) router.replace({ name: 'home' })
})
</script>

<template>
  <main class="profile-page">
    <div class="profile-top">
      <button type="button" class="round-btn" aria-label="Back to shutters" title="Back" @click="router.push({ name: 'home' })">
        <q-icon name="r_arrow_back" size="20px"></q-icon>
      </button>
      <h1>Administration</h1>
    </div>

    <div class="segmented admin-tabs" role="tablist">
      <button
        v-for="item in tabs"
        :key="item.value"
        type="button"
        role="tab"
        :class="{ 'is-selected': tab === item.value }"
        :aria-selected="tab === item.value"
        @click="tab = item.value"
      >
        {{ item.label }}
      </button>
    </div>

    <AdminLogsPanel v-if="tab === 'logs'"></AdminLogsPanel>
    <AdminUsersPanel v-else></AdminUsersPanel>
  </main>
</template>
