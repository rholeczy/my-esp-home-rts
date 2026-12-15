<script setup lang="ts">
import ShutterControls from '@/components/ShutterControls.vue'
import { iconClass } from '@/shutterIcons'
import type { PendingCommand, Shutter, ShutterAction } from '@/types/shutter'

defineProps<{ shutter: Shutter; pending: PendingCommand | null }>()
const emit = defineEmits<{
  command: [action: ShutterAction]
  edit: []
  remove: []
}>()
</script>

<template>
  <article class="shutter">
    <span class="shutter-icon"><q-icon :name="iconClass(shutter.icon)" size="30px"></q-icon></span>

    <div class="shutter-info">
      <h2>{{ shutter.name }}</h2>
      <span class="shutter-meta">RTS · ID {{ shutter.id }}</span>
    </div>

    <ShutterControls :shutter="shutter" :pending="pending" @command="emit('command', $event)"></ShutterControls>

    <div class="manage">
      <button type="button" class="round-btn" :aria-label="`Edit ${shutter.name}`" :disabled="pending !== null" @click="emit('edit')">
        <q-icon name="r_edit" size="19px"></q-icon>
      </button>
      <button type="button" class="round-btn is-danger" :aria-label="`Delete ${shutter.name}`" :disabled="pending !== null" @click="emit('remove')">
        <q-icon name="r_delete" size="19px"></q-icon>
      </button>
    </div>
  </article>
</template>
