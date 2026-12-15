<script setup lang="ts">
import type { ShutterAction } from '@/types/shutter'

defineProps<{ busy: ShutterAction | null; disabled: boolean }>()
const emit = defineEmits<{ command: [action: ShutterAction]; schedules: [] }>()
</script>

<template>
  <section class="bulk-bar" aria-label="All shutters">
    <button type="button" class="bulk-btn" :disabled="disabled" @click="emit('command', 'up')">
      <q-spinner v-if="busy === 'up'" size="18px"></q-spinner>
      <q-icon v-else name="r_keyboard_arrow_up" size="22px"></q-icon>
      Open all
    </button>
    <button type="button" class="bulk-btn" :disabled="disabled" @click="emit('command', 'down')">
      <q-spinner v-if="busy === 'down'" size="18px"></q-spinner>
      <q-icon v-else name="r_keyboard_arrow_down" size="22px"></q-icon>
      Close all
    </button>
    <button type="button" class="bulk-btn is-accent" @click="emit('schedules')">
      <q-icon name="r_schedule" size="20px"></q-icon>
      Schedules
    </button>
  </section>
</template>
