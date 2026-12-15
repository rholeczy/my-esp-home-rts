<script setup lang="ts">
import { computed, ref, watch } from 'vue'
import DayPicker from '@/components/DayPicker.vue'
import TimeField from '@/components/TimeField.vue'
import { ACTION_LABELS } from '@/scheduleFormat'
import type { Schedule, ScheduleAction, SchedulePayload } from '@/types/schedule'
import type { Shutter } from '@/types/shutter'

const props = defineProps<{
  // Null means "add a new schedule".
  schedule: Schedule | null
  shutters: Shutter[]
  loading: boolean
  error: string
}>()
const open = defineModel<boolean>({ required: true })
const emit = defineEmits<{ submit: [payload: SchedulePayload]; remove: [] }>()

const time = ref('07:00')
const days = ref<number[]>([0, 1, 2, 3, 4, 5, 6])
const action = ref<ScheduleAction>('up')
const label = ref('')
const allShutters = ref(true)
const selectedIds = ref<number[]>([])
const validationError = ref('')

const isEdit = computed(() => props.schedule !== null)
const shownError = computed(() => validationError.value || props.error)
const actions = Object.keys(ACTION_LABELS) as ScheduleAction[]

watch(open, (isOpen) => {
  if (!isOpen) return
  const current = props.schedule
  time.value = current?.time ?? '07:00'
  days.value = current ? [...current.days] : [0, 1, 2, 3, 4, 5, 6]
  action.value = current?.action === 'down' ? 'down' : 'up'
  label.value = current?.label ?? ''
  allShutters.value = current ? current.shutter_ids === null : true
  selectedIds.value = current?.shutter_ids ? [...current.shutter_ids] : []
  validationError.value = ''
})

function toggleShutter(id: number) {
  selectedIds.value = selectedIds.value.includes(id)
    ? selectedIds.value.filter((value) => value !== id)
    : [...selectedIds.value, id]
}

function submit() {
  if (!allShutters.value && selectedIds.value.length === 0) {
    validationError.value = 'Select at least one shutter.'
    return
  }

  validationError.value = ''
  emit('submit', {
    label: label.value.trim(),
    time: time.value,
    days: days.value,
    action: action.value,
    shutter_ids: allShutters.value ? null : [...selectedIds.value].sort((a, b) => a - b),
    enabled: props.schedule?.enabled ?? true,
  })
}
</script>

<template>
  <q-dialog v-model="open">
    <q-card class="dialog-card schedule-dialog">
      <q-form @submit.prevent="submit">
        <q-card-section class="schedule-dialog-head">
          <q-btn flat no-caps :ripple="false" class="btn-text" label="Cancel" :disable="loading" @click="open = false"></q-btn>
          <h2>{{ isEdit ? 'Edit schedule' : 'New schedule' }}</h2>
          <q-btn flat no-caps :ripple="false" class="btn-text is-accent" label="Save" type="submit" :loading="loading"></q-btn>
        </q-card-section>

        <q-card-section>
          <TimeField v-model="time"></TimeField>
        </q-card-section>

        <q-card-section class="dialog-fields schedule-fields">
          <div class="field">
            <span class="field-label">Repeat</span>
            <DayPicker v-model="days"></DayPicker>
            <p class="field-hint">{{ days.length === 0 ? 'Runs once, then turns itself off.' : '' }}</p>
          </div>

          <div class="field">
            <span class="field-label">Action</span>
            <div class="segmented" role="group" aria-label="Action">
              <button
                v-for="value in actions"
                :key="value"
                type="button"
                :class="{ 'is-selected': action === value }"
                :aria-pressed="action === value"
                @click="action = value"
              >
                {{ ACTION_LABELS[value] }}
              </button>
            </div>
          </div>

          <div class="field">
            <span class="field-label">Shutters</span>
            <div class="switch-row">
              <span>All shutters</span>
              <q-toggle v-model="allShutters" color="orange" aria-label="All shutters"></q-toggle>
            </div>
            <div v-if="!allShutters" class="chip-list">
              <button
                v-for="shutter in shutters"
                :key="shutter.id"
                type="button"
                class="chip"
                :class="{ 'is-selected': selectedIds.includes(shutter.id) }"
                :aria-pressed="selectedIds.includes(shutter.id)"
                @click="toggleShutter(shutter.id)"
              >
                {{ shutter.name }}
              </button>
            </div>
          </div>

          <label class="field">
            <span class="field-label">Label</span>
            <q-input v-model="label" outlined dense maxlength="80" placeholder="Morning" autocomplete="off"></q-input>
          </label>

          <p v-if="shownError" class="form-error" role="alert">{{ shownError }}</p>
        </q-card-section>

        <q-card-actions v-if="isEdit" class="dialog-actions">
          <q-btn flat no-caps :ripple="false" class="btn-danger-text" label="Delete schedule" :disable="loading" @click="emit('remove')"></q-btn>
        </q-card-actions>
      </q-form>
    </q-card>
  </q-dialog>
</template>
