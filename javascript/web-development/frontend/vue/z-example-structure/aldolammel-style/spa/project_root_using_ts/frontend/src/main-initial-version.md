## Minimal Vue initialization file:
In `/frontend/src/main.ts` (or `.js`):
```js
// Importing:
import { createApp } from 'vue'
import App from './App.vue'

// CSS globals:
import "./assets/styles/app.css";

// Declarations:
const app = createApp(App);

// Other configs:
// Reserved space...

// Installing Vue plugins:
// Reserved space... e.g. app.use(...)

// Finally, allowing app to be mounted in HTML:
app.mount("#app");
```

---
## And delete the files:
`/frontend/src/style.css`

---
## Tip:
If you are using a build-tool like Vite, avoid to use paths with `./`. Instead, use `@/`. More about:
- Vite: [/javascript/build-tools/vite/\_install](/javascript/build-tools/vite/_install.md)

---

