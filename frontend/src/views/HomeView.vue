<script setup lang="ts">
import { onMounted, ref } from 'vue'
import { useRouter } from 'vue-router'
import AppHeader from '@/components/AppHeader.vue'
import BulkActions from '@/components/BulkActions.vue'
import DeleteShutterDialog from '@/components/DeleteShutterDialog.vue'
import ShutterFormDialog from '@/components/ShutterFormDialog.vue'
import ShutterList from '@/components/ShutterList.vue'
import { ApiError } from '@/api/http'
import { shuttersApi } from '@/api/shutters'
import { useAuth } from '@/composables/useAuth'
import { useDevice } from '@/composables/useDevice'
import { useNotify } from '@/composables/useNotify'
import { useShutters } from '@/composables/useShutters'
import type { PendingCommand, Shutter, ShutterAction, ShutterPayload } from '@/types/shutter'

const router = useRouter()
const notify = useNotify()
const device = useDevice()
const { logout } = useAuth()
const { shutters, isLoading, load, create, update, remove } = useShutters()

const pending = ref<PendingCommand | null>(null)
const bulkPending = ref<ShutterAction | null>(null)

const isFormOpen = ref(false)
const isSaving = ref(false)
const formError = ref('')
const shutterToEdit = ref<Shutter | null>(null)

const isDeleteOpen = ref(false)
const isDeleting = ref(false)
const shutterToDelete = ref<Shutter | null>(null)

async function loadShutters() {
  try {
    await load()
  } catch {
    notify.error('Unable to load shutters.')
  }
}

async function sendCommand(shutter: Shutter, action: ShutterAction) {
  if (pending.value) return

  pending.value = { id: shutter.id, action }

  try {
    await shuttersApi.sendCommand(shutter.id, action)
    device.connected.value = true
  } catch (error) {
    if (error instanceof ApiError && error.status === 503) {
      device.connected.value = false
      notify.error('No ESP32 device is connected.')
    } else {
      notify.error(`${shutter.name} is unavailable.`)
    }
  } finally {
    pending.value = null
  }
}

async function sendToAll(action: ShutterAction) {
  if (pending.value || bulkPending.value) return

  bulkPending.value = action

  try {
    await shuttersApi.sendCommandToAll(action)
    device.connected.value = true
  } catch (error) {
    if (error instanceof ApiError && error.status === 503) {
      device.connected.value = false
      notify.error('No ESP32 device is connected.')
    } else {
      notify.error('Unable to reach the shutters.')
    }
  } finally {
    bulkPending.value = null
  }
}

function openForm(shutter: Shutter | null) {
  shutterToEdit.value = shutter
  formError.value = ''
  isFormOpen.value = true
}

async function submitForm(payload: ShutterPayload) {
  const target = shutterToEdit.value

  if (target && payload.id === target.id && payload.name === target.name && payload.icon === target.icon) {
    isFormOpen.value = false
    return
  }

  isSaving.value = true
  formError.value = ''

  try {
    const saved = target ? await update(target, payload) : await create(payload)
    isFormOpen.value = false
    notify.success(`${saved.name} ${target ? 'updated' : 'added'}.`)
  } catch (error) {
    if (error instanceof ApiError && error.status === 409) {
      formError.value = 'This shutter ID already exists.'
    } else {
      formError.value = target ? 'Unable to update this shutter.' : 'Unable to add this shutter.'
    }
  } finally {
    isSaving.value = false
  }
}

function openDelete(shutter: Shutter) {
  shutterToDelete.value = shutter
  isDeleteOpen.value = true
}

async function confirmDelete() {
  const target = shutterToDelete.value
  if (!target) return

  isDeleting.value = true

  try {
    await remove(target)
    isDeleteOpen.value = false
    notify.success(`${target.name} deleted.`)
  } catch {
    notify.error('Unable to delete this shutter.')
  } finally {
    isDeleting.value = false
  }
}

onMounted(() => {
  loadShutters()
  device.refresh()
})
</script>

<template>
  <main class="page">
    <AppHeader :device-connected="device.connected.value" @profile="router.push({ name: 'profile' })" @admin="router.push({ name: 'admin' })" @logout="logout"></AppHeader>

    <BulkActions
      :busy="bulkPending"
      :disabled="bulkPending !== null || pending !== null || shutters.length === 0"
      @command="sendToAll"
      @schedules="router.push({ name: 'schedules' })"
    ></BulkActions>

    <ShutterList
      :shutters="shutters"
      :is-loading="isLoading"
      :pending="pending"
      @command="sendCommand"
      @add="openForm(null)"
      @edit="openForm"
      @remove="openDelete"
    ></ShutterList>
  </main>

  <ShutterFormDialog v-model="isFormOpen" :shutter="shutterToEdit" :loading="isSaving" :error="formError" @submit="submitForm"></ShutterFormDialog>
  <DeleteShutterDialog v-model="isDeleteOpen" :shutter="shutterToDelete" :loading="isDeleting" @confirm="confirmDelete"></DeleteShutterDialog>
</template>
