<script setup lang="ts">
import { computed } from 'vue'
import { ACTION_LABELS, describeDays, describeTargets } from '@/scheduleFormat'
import type { Schedule } from '@/types/schedule'

const props = defineProps<{ schedule: Schedule; shutterNames: Map<number, string> }>()
const emit = defineEmits<{ edit: []; toggle: [enabled: boolean] }>()

const summary = computed(
  () => `${ACTION_LABELS[props.schedule.action]} · ${describeTargets(props.schedule, props.shutterNames)}`,
)
</script>

<template>
  <article class="schedule-card" :class="{ 'is-off': !schedule.enabled }">
    <button type="button" class="schedule-main" @click="emit('edit')">
      <span class="schedule-time">{{ schedule.time }}</span>
      <span class="schedule-label">{{ schedule.label || 'Schedule' }}, {{ describeDays(schedule.days).toLowerCase() }}</span>
      <span class="schedule-summary">{{ summary }}</span>
    </button>
    <q-toggle
      :model-value="schedule.enabled"
      color="orange"
      :aria-label="`Enable ${schedule.label || schedule.time}`"
      @update:model-value="emit('toggle', $event)"
    ></q-toggle>
  </article>
</template>
