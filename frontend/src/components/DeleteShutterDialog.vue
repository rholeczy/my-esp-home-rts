<script setup lang="ts">
import type { Shutter } from '@/types/shutter'

defineProps<{ shutter: Shutter | null; loading: boolean }>()
const open = defineModel<boolean>({ required: true })
const emit = defineEmits<{ confirm: [] }>()
</script>

<template>
  <q-dialog v-model="open">
    <q-card class="dialog-card">
      <q-card-section>
        <h2>Delete {{ shutter?.name }}?</h2>
        <p class="dialog-copy">This removes the shutter from the application. Its ESP32 configuration is not changed.</p>
      </q-card-section>

      <q-card-actions align="right" class="dialog-actions">
        <q-btn flat no-caps :ripple="false" class="btn-secondary" label="Cancel" :disable="loading" @click="open = false"></q-btn>
        <q-btn unelevated no-caps :ripple="false" class="btn-danger" label="Delete" :loading="loading" @click="emit('confirm')"></q-btn>
      </q-card-actions>
    </q-card>
  </q-dialog>
</template>
