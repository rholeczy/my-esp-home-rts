<script setup lang="ts">
import PasswordForm from '@/components/PasswordForm.vue'
import ProfileInfoForm from '@/components/ProfileInfoForm.vue'
import ProfilePhotoSection from '@/components/ProfilePhotoSection.vue'
</script>

<template>
  <main class="profile-page">
    <div class="profile-top">
      <button type="button" class="round-btn" aria-label="Back to shutters" title="Back" @click="$router.push({ name: 'home' })">
        <q-icon name="r_arrow_back" size="20px"></q-icon>
      </button>
      <h1>Profile</h1>
    </div>

    <div class="profile-stack">
      <ProfilePhotoSection></ProfilePhotoSection>
      <ProfileInfoForm></ProfileInfoForm>
      <PasswordForm></PasswordForm>
    </div>
  </main>
</template>
