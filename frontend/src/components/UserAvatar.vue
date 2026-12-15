<script setup lang="ts">
import { computed } from 'vue'

const props = withDefaults(defineProps<{ username: string; src?: string; size?: number }>(), { src: '', size: 40 })

const initial = computed(() => props.username.trim().charAt(0).toUpperCase() || '?')
</script>

<template>
  <span class="avatar" :style="{ '--avatar-size': `${size}px` }" aria-hidden="true">
    <img v-if="src" :src="src" alt="" draggable="false">
    <template v-else>{{ initial }}</template>
  </span>
</template>
