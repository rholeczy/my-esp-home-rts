import 'quasar/src/css/index.sass'
import '@quasar/extras/material-icons-round/material-icons-round.css'
import './assets/main.css'

import { createApp } from 'vue'
import { Dark, Notify, Quasar } from 'quasar'
import App from './App.vue'
import { router } from './router'

createApp(App)
  .use(router)
  .use(Quasar, {
    plugins: { Dark, Notify },
    config: {
      dark: true,
      brand: { primary: '#ff9f0a', dark: '#1c1c1e', 'dark-page': '#0e0e0f' },
      notify: { position: 'top', timeout: 2600, classes: 'app-notify' },
    },
  })
  .mount('#app')
