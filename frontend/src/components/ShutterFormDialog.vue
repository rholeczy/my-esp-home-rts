<script setup lang="ts">
import { computed, ref, watch } from 'vue'
import IconPicker from '@/components/IconPicker.vue'
import { DEFAULT_SHUTTER_ICON } from '@/shutterIcons'
import type { Shutter, ShutterPayload } from '@/types/shutter'

const props = defineProps<{
  // Null means "add a new shutter".
  shutter: Shutter | null
  loading: boolean
  error: string
}>()
const open = defineModel<boolean>({ required: true })
const emit = defineEmits<{ submit: [payload: ShutterPayload] }>()

const id = ref('')
const name = ref('')
const icon = ref(DEFAULT_SHUTTER_ICON)
const validationError = ref('')

const isEdit = computed(() => props.shutter !== null)
const shownError = computed(() => validationError.value || props.error)

watch(open, (isOpen) => {
  if (!isOpen) return
  id.value = props.shutter ? String(props.shutter.id) : ''
  name.value = props.shutter?.name ?? ''
  icon.value = props.shutter?.icon || DEFAULT_SHUTTER_ICON
  validationError.value = ''
})

function submit() {
  const numericId = Number(id.value)
  const trimmedName = name.value.trim()

  if (!Number.isInteger(numericId) || numericId <= 0 || !trimmedName) {
    validationError.value = 'Enter a positive numeric ID and a name.'
    return
  }

  validationError.value = ''
  emit('submit', { id: numericId, name: trimmedName, icon: icon.value })
}
</script>

<template>
  <q-dialog v-model="open">
    <q-card class="dialog-card">
      <q-form @submit.prevent="submit">
        <q-card-section>
          <h2>{{ isEdit ? 'Edit shutter' : 'Add a shutter' }}</h2>
          <p class="dialog-copy">
            {{ isEdit ? 'The ID must match the one configured on your ESP32.' : 'Use the same numeric ID configured on your ESP32.' }}
          </p>
        </q-card-section>

        <q-card-section class="dialog-fields">
          <label class="field">
            <span class="field-label">Shutter ID</span>
            <q-input v-model="id" outlined dense mask="#########" inputmode="numeric" autocomplete="off" :autofocus="!isEdit"></q-input>
          </label>
          <label class="field">
            <span class="field-label">Name</span>
            <q-input v-model="name" outlined dense maxlength="80" placeholder="Living room" autocomplete="off" :autofocus="isEdit"></q-input>
          </label>
          <div class="field">
            <span class="field-label">Icon</span>
            <IconPicker v-model="icon" :disable="loading"></IconPicker>
          </div>
          <p v-if="shownError" class="form-error" role="alert">{{ shownError }}</p>
        </q-card-section>

        <q-card-actions align="right" class="dialog-actions">
          <q-btn flat no-caps :ripple="false" class="btn-secondary" label="Cancel" :disable="loading" @click="open = false"></q-btn>
          <q-btn unelevated no-caps :ripple="false" class="btn-primary" :label="isEdit ? 'Save' : 'Add shutter'" type="submit" :loading="loading"></q-btn>
        </q-card-actions>
      </q-form>
    </q-card>
  </q-dialog>
</template>
