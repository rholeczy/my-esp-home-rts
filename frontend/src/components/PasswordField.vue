<script setup lang="ts">
import { ref } from 'vue'

defineProps<{ autocomplete: string; disable?: boolean }>()
const model = defineModel<string>({ required: true })

const visible = ref(false)
</script>

<template>
  <q-input v-model="model" outlined dense maxlength="128" :type="visible ? 'text' : 'password'" :autocomplete="autocomplete" :disable="disable">
    <template #append>
      <q-icon
        :name="visible ? 'r_visibility_off' : 'r_visibility'"
        class="cursor-pointer password-toggle"
        size="20px"
        role="button"
        tabindex="0"
        :aria-label="visible ? 'Hide password' : 'Show password'"
        @click="visible = !visible"
        @keydown.enter.prevent="visible = !visible"
        @keydown.space.prevent="visible = !visible"
      ></q-icon>
    </template>
  </q-input>
</template>
