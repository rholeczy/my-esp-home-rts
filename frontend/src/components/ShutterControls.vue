<script setup lang="ts">
import type { PendingCommand, Shutter, ShutterAction } from '@/types/shutter'

const props = defineProps<{ shutter: Shutter; pending: PendingCommand | null }>()
const emit = defineEmits<{ command: [action: ShutterAction] }>()

const CONTROLS: { action: ShutterAction; label: string; icon: string }[] = [
  { action: 'up', label: 'Up', icon: 'r_arrow_upward' },
  { action: 'my', label: 'Stop', icon: 'r_stop' },
  { action: 'down', label: 'Down', icon: 'r_arrow_downward' },
]

function isPending(action: ShutterAction) {
  return props.pending?.id === props.shutter.id && props.pending.action === action
}
</script>

<template>
  <div class="controls">
    <button
      v-for="control in CONTROLS"
      :key="control.action"
      type="button"
      class="control"
      :class="{ 'is-stop': control.action === 'my' }"
      :aria-label="`${control.label} ${shutter.name}`"
      :disabled="pending !== null"
      @click="emit('command', control.action)"
    >
      <span class="control-circle">
        <q-spinner v-if="isPending(control.action)" size="20px"></q-spinner>
        <q-icon v-else :name="control.icon" size="24px"></q-icon>
      </span>
      <span class="control-label">{{ control.label }}</span>
    </button>
  </div>
</template>
