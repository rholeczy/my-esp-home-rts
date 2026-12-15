<script setup lang="ts">
import { WEEKDAYS } from '@/scheduleFormat'

const days = defineModel<number[]>({ required: true })

function toggle(day: number) {
  days.value = days.value.includes(day) ? days.value.filter((value) => value !== day) : [...days.value, day].sort()
}
</script>

<template>
  <div class="day-picker" role="group" aria-label="Repeat on">
    <button
      v-for="day in WEEKDAYS"
      :key="day.value"
      type="button"
      class="day-option"
      :class="{ 'is-selected': days.includes(day.value) }"
      :aria-pressed="days.includes(day.value)"
      :aria-label="day.name"
      :title="day.name"
      @click="toggle(day.value)"
    >
      {{ day.short }}
    </button>
  </div>
</template>
