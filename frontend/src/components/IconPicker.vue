<script setup lang="ts">
import { SHUTTER_ICONS, iconClass } from '@/shutterIcons'

const model = defineModel<string>({ required: true })
defineProps<{ disable?: boolean }>()
</script>

<template>
  <div class="icon-picker" role="group" aria-label="Icon">
    <button
      v-for="icon in SHUTTER_ICONS"
      :key="icon.name"
      type="button"
      class="icon-option"
      :class="{ selected: model === icon.name }"
      :title="icon.label"
      :aria-label="icon.label"
      :aria-pressed="model === icon.name"
      :disabled="disable"
      @click="model = icon.name"
    >
      <q-icon :name="iconClass(icon.name)" size="22px"></q-icon>
    </button>
  </div>
</template>
