<script setup lang="ts">
import { useDeviceStatus } from '@/composables/useDevice'

const props = defineProps<{ connected: boolean | null }>()

const { label, state } = useDeviceStatus(() => props.connected)
</script>

<template>
  <p class="device-pill" :class="state" role="status" aria-live="polite">
    <span class="dot" aria-hidden="true"></span>{{ label }}
  </p>
</template>
