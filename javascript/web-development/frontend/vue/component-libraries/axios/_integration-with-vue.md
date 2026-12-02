#### JavaScript > Front-end > Vue > Components & Libraries
# Integrating Axios with Vue

---
## Before:
- Assuming you already installed Axios: [/javascript/web-development/backend/nodejs/component-libraries/axios-api/axios](/javascript/web-development/backend/nodejs/component-libraries/axios-api/axios.md)

---
## 1) Basic integration:
Common steps no matter the project's application architecture!

- [ ] 1A.1) In `/frontend/.env` file (DON'T in back-end `.env`), add these lines below. Case you need a front-end's `.env` file: [/environment-variables/env-for-local/in-frontend/env](/environment-variables/env-for-local/in-frontend/env.md)
```python
VITE_PROD_BASE_URL=https://client-main-domain.com
# Under Production, replace it by VITE_PROD_BASE_URL value!
VITE_BASE_URL=http://localhost:<django port>
```

==CRITICAL:==
Vue with [Vite](/javascript/build-tools/vite/_install.md) mandatorily requires env vars with `VITE_` prefix!

- [ ] 1A.2) In `/frontend/src/main.js` (or `.ts`) file, include it:
```js
// Importing:
//...
import axios from 'axios';

// Declarations:
//...

// Other configs:
// Vite automatically searches for VITE_ prefix env vars:
axios.defaults.baseURL = import.meta.env.VITE_BASE_URL;  // Where Django's running currently!

// Installing Vue plugins:
//...
```

---
## 2) (If applicable) Authentication strategy:

- [ ] Make a choice:
	- 2A) This project doesn't need any user authentication.
	- 2B) This project needs user authentication, but right now gimme the fatest implementation solution for initial development: [/javascript/web-development/frontend/vue/3-frontend-initial-development/authentication-simulator](/javascript/web-development/frontend/vue/3-frontend-initial-development/authentication-simulator.md)
	- 2C) This project needs user authentication and I need the final solution since the beginning: [/javascript/web-development/frontend/vue/4-backend-integration/authentication](/javascript/web-development/frontend/vue/4-backend-integration/authentication.md)

---

Done.

