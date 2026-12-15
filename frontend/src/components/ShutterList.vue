<script setup lang="ts">
import ShutterCard from '@/components/ShutterCard.vue'
import type { PendingCommand, Shutter, ShutterAction } from '@/types/shutter'

defineProps<{ shutters: Shutter[]; isLoading: boolean; pending: PendingCommand | null }>()
const emit = defineEmits<{
  command: [shutter: Shutter, action: ShutterAction]
  add: []
  edit: [shutter: Shutter]
  remove: [shutter: Shutter]
}>()
</script>

<template>
  <section class="shutters" aria-label="Shutter controls">
    <template v-if="isLoading">
      <div v-for="index in 3" :key="index" class="skeleton" aria-hidden="true"></div>
    </template>

    <template v-else>
      <div v-if="shutters.length === 0" class="empty-state">
        <h2>No shutters yet</h2>
        <p>Add your first shutter to start controlling it.</p>
      </div>

      <ShutterCard
        v-for="shutter in shutters"
        :key="shutter.id"
        :shutter="shutter"
        :pending="pending"
        @command="emit('command', shutter, $event)"
        @edit="emit('edit', shutter)"
        @remove="emit('remove', shutter)"
      ></ShutterCard>

      <button type="button" class="add-card" @click="emit('add')">
        <span class="add-card-icon"><q-icon name="r_add" size="20px"></q-icon></span>
        Add a shutter
      </button>
    </template>
  </section>
</template>
