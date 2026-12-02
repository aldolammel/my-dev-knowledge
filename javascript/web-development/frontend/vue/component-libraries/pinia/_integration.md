#### JavaScript > Vue > Pinia
# Integration

---
## Before:
1. Assuming you already installed Pinia: [/javascript/web-development/frontend/vue/component-libraries/pinia/\_install](/javascript/web-development/frontend/vue/component-libraries/pinia/_install.md)
2. Remember: overview of the Pinia state workflow:
![](/javascript/web-development/frontend/vue/component-libraries/pinia/pinia-workflow.png)

---
## 1) Starting Pinia service:
- [ ] In `/frontend/src/main.ts` (or `.js`):
```js
// Importing:
// ...
import { createPinia } from "pinia";

// Declarations:
// ...
const pinia = createPinia();

// Installing Vue plugins:
// ...
app.use(pinia);

// ...
```

---

Done.

---
## Pinia data-flow:
[/javascript/web-development/frontend/vue/component-libraries/pinia/pinia-data-flow](/javascript/web-development/frontend/vue/component-libraries/pinia/pinia-data-flow.md)
## Vue user authentication:
Using Axios and Pinia: [/javascript/web-development/frontend/vue/4-backend-integration/authentication](/javascript/web-development/frontend/vue/4-backend-integration/authentication.md)



