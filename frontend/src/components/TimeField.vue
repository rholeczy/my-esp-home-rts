<script setup lang="ts">
import { computed } from 'vue'

// "HH:MM" in 24-hour format.
const time = defineModel<string>({ required: true })

const hours = computed(() => time.value.slice(0, 2))
const minutes = computed(() => time.value.slice(3, 5))

function pad(value: number) {
  return String(value).padStart(2, '0')
}

function setPart(part: 'hours' | 'minutes', raw: string) {
  const max = part === 'hours' ? 23 : 59
  const value = Math.min(Math.max(Number.parseInt(raw, 10) || 0, 0), max)
  time.value = part === 'hours' ? `${pad(value)}:${minutes.value}` : `${hours.value}:${pad(value)}`
}

function step(part: 'hours' | 'minutes', delta: number) {
  const size = part === 'hours' ? 24 : 60
  const current = Number(part === 'hours' ? hours.value : minutes.value)
  setPart(part, String((current + delta + size) % size))
}

function onKey(event: KeyboardEvent, part: 'hours' | 'minutes') {
  if (event.key !== 'ArrowUp' && event.key !== 'ArrowDown') return
  event.preventDefault()
  step(part, event.key === 'ArrowUp' ? 1 : -1)
}

function onInput(event: Event, part: 'hours' | 'minutes') {
  const input = event.target as HTMLInputElement
  const digits = input.value.replace(/\D/g, '').slice(-2)
  setPart(part, digits)
  input.value = part === 'hours' ? hours.value : minutes.value
}
</script>

<template>
  <div class="time-field" role="group" aria-label="Time">
    <input
      class="time-part"
      inputmode="numeric"
      aria-label="Hours"
      :value="hours"
      @input="onInput($event, 'hours')"
      @keydown="onKey($event, 'hours')"
      @focus="($event.target as HTMLInputElement).select()"
    >
    <span class="time-colon">:</span>
    <input
      class="time-part"
      inputmode="numeric"
      aria-label="Minutes"
      :value="minutes"
      @input="onInput($event, 'minutes')"
      @keydown="onKey($event, 'minutes')"
      @focus="($event.target as HTMLInputElement).select()"
    >
  </div>
</template>
