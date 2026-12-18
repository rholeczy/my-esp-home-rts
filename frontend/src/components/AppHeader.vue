<script setup lang="ts">
import DeviceStatus from '@/components/DeviceStatus.vue'
import UserAvatar from '@/components/UserAvatar.vue'
import { useProfile } from '@/composables/useProfile'

defineProps<{ deviceConnected: boolean | null }>()
const emit = defineEmits<{ profile: []; admin: []; logout: [] }>()

const { profile, avatarUrl } = useProfile()
</script>

<template>
  <header class="page-header">
    <div class="brand">
      <img class="brand-mark" src="@/assets/app-icon.png" alt="" width="52" height="52">
      <div>
        <h1>My shutters</h1>
        <p class="subtitle">Control your Somfy RTS shutters from anywhere.</p>
      </div>
    </div>

    <div class="header-actions">
      <DeviceStatus :connected="deviceConnected"></DeviceStatus>

      <button v-if="profile?.is_admin" type="button" class="round-btn" aria-label="Administration" title="Administration" @click="emit('admin')">
        <q-icon name="r_settings" size="20px"></q-icon>
      </button>

      <button v-if="profile" type="button" class="avatar-btn" aria-label="Account">
        <UserAvatar :username="profile.username" :src="avatarUrl"></UserAvatar>
        <q-menu anchor="bottom right" self="top right" :offset="[0, 8]" class="account-menu" transition-show="none" transition-hide="none">
          <div class="account-summary">
            <strong>{{ profile.username }}</strong>
            <span v-if="profile.email">{{ profile.email }}</span>
          </div>
          <q-list>
            <q-item v-close-popup clickable @click="emit('profile')">
              <q-item-section avatar><q-icon name="r_person" size="20px"></q-icon></q-item-section>
              <q-item-section>Profile</q-item-section>
            </q-item>
            <q-item v-close-popup clickable @click="emit('logout')">
              <q-item-section avatar><q-icon name="r_logout" size="20px"></q-icon></q-item-section>
              <q-item-section>Sign out</q-item-section>
            </q-item>
          </q-list>
        </q-menu>
      </button>
    </div>
  </header>
</template>
