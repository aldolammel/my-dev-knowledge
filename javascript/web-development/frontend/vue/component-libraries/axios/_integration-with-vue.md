#### JavaScript > Front-end > Vue > Components & Libraries
# Integrating Axios with Vue

---
## Before:
- Assuming you already installed Axios: [/javascript/web-development/backend/nodejs/component-libraries/axios-api/axios](/javascript/web-development/backend/nodejs/component-libraries/axios-api/axios.md)

---
## 1) Basic integration:
Common steps no matter the project's application architecture!

- [ ] 1A.1) In `/frontend/.env` file (DON'T in the back-end `.env`), add these lines below. Case you need a front-end's `.env` file: [/environment-variables/env-for-local/in-frontend/env](/environment-variables/env-for-local/in-frontend/env.md)
```python
VITE_PROD_BASE_URL=https://client-main-domain.com
# Under Production, replace it by VITE_PROD_BASE_URL value!
VITE_BASE_URL=http://localhost:<django port>
```

==CRITICAL:==
Vue with [Vite](/javascript/build-tools/vite/_install.md) mandatorily requires env vars with `VITE_` prefix!

- [ ] 1A.2) Create the `/frontend/src/api/http.ts` (or `.js`) file to avoid the use global Axios configs:
```js
// It's a dedicated Axios instance, avoiding to use across the app the global Axios config.
// Where Axios is needed, call this and http constant in replace the "import axios from 'axios';".
import axios from 'axios';

export const http = axios.create({
	// Vite automatically searches for VITE_ prefix env vars:
	baseURL: import.meta.env.VITE_BASE_URL, // Where Django's running currently!
	
	// Authentication strategy - Back-end session + CSRF (cookie-based auth):
	// Reserved space...
});
```

So where you need the Axios config, probably you can call `import { http } from '@/api/http'` instead of the global config (`import axios from 'axios'`) but not everywhere.

---
## 2) (If applicable) Authentication strategy:

- [ ] Make a choice:
	- 2A) This project doesn't need any user authentication.
	- 2B) This project needs user authentication, but right now gimme the fastest implementation solution for initial development: [/javascript/web-development/frontend/vue/3-frontend-initial-development/authentication-simulator](/javascript/web-development/frontend/vue/3-frontend-initial-development/authentication-simulator.md)
	- 2C) This project needs user authentication and I need the final solution since the beginning: [/javascript/web-development/frontend/vue/4-backend-integration/authentication](/javascript/web-development/frontend/vue/4-backend-integration/authentication.md)

---

Done.

