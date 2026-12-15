<script setup lang="ts">
import DeviceStatus from '@/components/DeviceStatus.vue'

defineProps<{ deviceConnected: boolean | null }>()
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

    <DeviceStatus :connected="deviceConnected"></DeviceStatus>
  </header>
</template>
