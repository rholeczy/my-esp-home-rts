<script setup lang="ts">
import { computed, onMounted, ref, watch } from 'vue'
import { useLogs } from '@/composables/useLogs'
import { useNotify } from '@/composables/useNotify'
import type { LogLevel } from '@/types/log'

const notify = useNotify()
const { days, entries, isLoading, loadDays, loadEntries } = useLogs()

const selectedDate = ref('')
const level = ref<LogLevel | ''>('')

const levels: { value: LogLevel | ''; label: string }[] = [
  { value: '', label: 'All' },
  { value: 'info', label: 'Info' },
  { value: 'warning', label: 'Warnings' },
  { value: 'error', label: 'Errors' },
]

const timeFormat = new Intl.DateTimeFormat('en-GB', { hour: '2-digit', minute: '2-digit', second: '2-digit' })

const dayOptions = computed(() =>
  days.value.map(({ date, count }) => ({
    date,
    count,
    label: `${date.slice(8, 10)}/${date.slice(5, 7)}`,
  })),
)

async function refresh() {
  try {
    await loadEntries(selectedDate.value, level.value || undefined)
  } catch {
    notify.error('Unable to load the logs.')
  }
}

onMounted(async () => {
  try {
    await loadDays()
    selectedDate.value = days.value[0]?.date ?? ''
  } catch {
    notify.error('Unable to load the logs.')
  }
})

watch([selectedDate, level], () => {
  if (selectedDate.value) refresh()
})
</script>

<template>
  <section class="logs-panel">
    <q-tabs
      v-model="selectedDate"
      class="log-days"
      dense
      no-caps
      shrink
      inline-label
      outside-arrows
      mobile-arrows
      left-icon="r_chevron_left"
      right-icon="r_chevron_right"
      active-class="is-selected"
      indicator-color="transparent"
      aria-label="Day"
    >
      <q-tab v-for="day in dayOptions" :key="day.date" :name="day.date" :ripple="false">
        {{ day.label }}
        <span class="chip-count">{{ day.count }}</span>
      </q-tab>
    </q-tabs>

    <div class="segmented" role="group" aria-label="Level">
      <button
        v-for="option in levels"
        :key="option.value"
        type="button"
        :class="{ 'is-selected': level === option.value }"
        :aria-pressed="level === option.value"
        @click="level = option.value"
      >
        {{ option.label }}
      </button>
    </div>

    <p class="log-note">Logs are deleted automatically after 7 days.</p>

    <p v-if="!isLoading && entries.length === 0" class="schedule-empty">No logs for this day.</p>

    <ul v-else class="log-list">
      <li v-for="entry in entries" :key="entry.id" class="log-row" :class="`is-${entry.level}`">
        <span class="log-time">{{ timeFormat.format(new Date(entry.created_at)) }}</span>
        <span class="log-dot" :title="entry.level"></span>
        <span class="log-body">
          <span class="log-message">{{ entry.message }}</span>
          <span class="log-meta">{{ entry.category }}<template v-if="entry.username"> · {{ entry.username }}</template></span>
        </span>
      </li>
    </ul>
  </section>
</template>
