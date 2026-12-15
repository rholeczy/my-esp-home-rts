<script setup lang="ts">
import { computed, onBeforeUnmount, onMounted, ref } from 'vue'
import ScheduleCard from '@/components/ScheduleCard.vue'
import ScheduleEditorDialog from '@/components/ScheduleEditorDialog.vue'
import { ApiError } from '@/api/http'
import { schedulesApi } from '@/api/schedules'
import { shuttersApi } from '@/api/shutters'
import { useNotify } from '@/composables/useNotify'
import { useSchedules } from '@/composables/useSchedules'
import type { Schedule, SchedulePayload } from '@/types/schedule'
import type { Shutter } from '@/types/shutter'

const notify = useNotify()
const { schedules, isLoading, load, create, update, setEnabled, remove } = useSchedules()

const shutters = ref<Shutter[]>([])
const shutterNames = computed(() => new Map(shutters.value.map(({ id, name }) => [id, name])))

const timezone = ref('')
const offsetMs = ref(0)
const nowMs = ref(Date.now())
let clockTimer: number | undefined

// The server wall-clock time, shown without the browser's own time zone.
const serverTime = computed(() => {
  if (!timezone.value) return ''
  return new Intl.DateTimeFormat('en-GB', { timeZone: timezone.value, hour: '2-digit', minute: '2-digit' }).format(
    nowMs.value + offsetMs.value,
  )
})

async function loadClock() {
  try {
    const clock = await schedulesApi.clock()
    timezone.value = clock.timezone
    offsetMs.value = new Date(clock.now).getTime() - Date.now()
  } catch {
    timezone.value = ''
  }
}

const isEditorOpen = ref(false)
const isSaving = ref(false)
const formError = ref('')
const scheduleToEdit = ref<Schedule | null>(null)

function openEditor(schedule: Schedule | null) {
  scheduleToEdit.value = schedule
  formError.value = ''
  isEditorOpen.value = true
}

async function submit(payload: SchedulePayload) {
  const target = scheduleToEdit.value
  isSaving.value = true
  formError.value = ''

  try {
    if (target) await update(target, payload)
    else await create(payload)
    isEditorOpen.value = false
  } catch (error) {
    formError.value =
      error instanceof ApiError && error.status === 422 ? 'Check the selected shutters.' : 'Unable to save this schedule.'
  } finally {
    isSaving.value = false
  }
}

async function toggle(schedule: Schedule, enabled: boolean) {
  try {
    await setEnabled(schedule, enabled)
  } catch {
    notify.error('Unable to update this schedule.')
  }
}

async function removeEditing() {
  const target = scheduleToEdit.value
  if (!target) return

  isSaving.value = true
  try {
    await remove(target)
    isEditorOpen.value = false
    notify.success('Schedule deleted.')
  } catch {
    formError.value = 'Unable to delete this schedule.'
  } finally {
    isSaving.value = false
  }
}

onBeforeUnmount(() => window.clearInterval(clockTimer))

onMounted(async () => {
  loadClock()
  clockTimer = window.setInterval(() => (nowMs.value = Date.now()), 15000)
  try {
    const [, list] = await Promise.all([load(), shuttersApi.list()])
    shutters.value = list
  } catch {
    notify.error('Unable to load schedules.')
  }
})
</script>

<template>
  <main class="profile-page">
    <div class="profile-top">
      <button type="button" class="round-btn" aria-label="Back to shutters" title="Back" @click="$router.push({ name: 'home' })">
        <q-icon name="r_arrow_back" size="20px"></q-icon>
      </button>
      <h1>Schedules</h1>
      <button type="button" class="round-btn is-accent push-right" aria-label="Add a schedule" title="Add" @click="openEditor(null)">
        <q-icon name="r_add" size="22px"></q-icon>
      </button>
    </div>

    <p v-if="serverTime" class="clock-note">Server time {{ serverTime }} · {{ timezone }}</p>

    <p v-if="!isLoading && schedules.length === 0" class="schedule-empty">
      No schedules yet. Add one to open or close your shutters automatically.
    </p>

    <div class="schedule-list">
      <ScheduleCard
        v-for="schedule in schedules"
        :key="schedule.id"
        :schedule="schedule"
        :shutter-names="shutterNames"
        @edit="openEditor(schedule)"
        @toggle="toggle(schedule, $event)"
      ></ScheduleCard>
    </div>
  </main>

  <ScheduleEditorDialog
    v-model="isEditorOpen"
    :schedule="scheduleToEdit"
    :shutters="shutters"
    :loading="isSaving"
    :error="formError"
    @submit="submit"
    @remove="removeEditing"
  ></ScheduleEditorDialog>
</template>
