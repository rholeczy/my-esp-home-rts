import { createRouter, createWebHashHistory } from 'vue-router'
import HomeView from '@/views/HomeView.vue'
import SchedulesView from '@/views/SchedulesView.vue'
import ProfileView from '@/views/ProfileView.vue'

// Hash history keeps the relative asset and API URLs working from any route.
export const router = createRouter({
  history: createWebHashHistory(),
  routes: [
    { path: '/', name: 'home', component: HomeView },
    { path: '/profile', name: 'profile', component: ProfileView },
    { path: '/schedules', name: 'schedules', component: SchedulesView },
    { path: '/:pathMatch(.*)*', redirect: { name: 'home' } },
  ],
})
