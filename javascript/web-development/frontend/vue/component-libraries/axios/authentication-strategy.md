#### JavaScript > Front-end > Vue > Components & Libraries > Axios
# Authentication strategy on Vue

---
## Before:
- [ ] Assuming you already completed the basic Axios integration on Vue: [/javascript/web-development/frontend/vue/component-libraries/axios/integration-with-vue](/javascript/web-development/frontend/vue/component-libraries/axios/integration-with-vue.md)
- [ ] Assuming your state management solution is or will be Pinia (don't worries about it right now).
- [ ] Assuming your project has a back-end and its development is considerably further along than the front-end development (you'll need the back-end team support).

---

## 1) Which authentication strategy this project follows:
- 1A) [Session](/concepts-dev/session.md) + [CSRF cookies](/concepts-dev/csrf.md) (great choice for regular SPA and MPA projects).
- 1B) DRF Token auth (built into DRF) - SOON...
- 1C) JWT. - SOON...

.....................................

### 1A) Session + CSRF cookies
- [ ] 1A.1) In `/frontend/src/main.js` (or `.ts`):
```ts
// Importing:
//...

// Declarations:
//...

// Other configs:
//...
// Back-end session + CSRF (cookie-based auth):
axios.defaults.withCredentials = true;
axios.defaults.xsrfCookieName = "csrftoken";
axios.defaults.xsrfHeaderName = "X-CSRFToken";

// Installing Vue plugins:
//...
```

- [ ] 1A.2) (If applicable) Case TypeScript, declare the authentication types in `/frontend/src/types/auth.ts`:
Project's documentation like [ERD](/web-development/document-templates/erd.md), [TDD](/web-development/document-templates/tdd.md). Don't trust in art design to confirm fields like these ones.
E.g. basic situation:
```ts
export interface LoginPayload {
  email: string;  // or username: string;
  password: string;
}

export interface User {
  id: number;
  email: string;
  username: string;
}


```

- [ ] 1A.3) API layer in `/frontend/src/api/auth.ts`:
```ts
import axios from "axios";
import type { LoginPayload, User } from "@/types/auth";

const BASE = "/api/auth";

export const authApi = {
  // Makes BACK-END set the `csrftoken` cookie (needed before any unsafe request):
  async fetchCsrf(): Promise<void> {
    await axios.get(`${BASE}/csrf/`);
  },

  async login(payload: LoginPayload): Promise<User> {
    const { data } = await axios.post<User>(`${BASE}/login/`, payload);
    return data;
  },

  async logout(): Promise<void> {
    await axios.post(`${BASE}/logout/`);
  },

  async me(): Promise<User> {
    const { data } = await axios.get<User>(`${BASE}/me/`);
    return data;
  },
};
```

- [ ] 1A.4) Setup store, and using Pinia benefits as project's states manager, do it in `/frontend/src/stores/auth.ts`:
```ts
import { computed, ref } from "vue";
import { defineStore } from "pinia";
import axios from "axios";
import { authApi } from "@/api/auth";
import type { LoginPayload, User } from "@/types/auth";

export const useAuthStore = defineStore("auth", () => {
  // State:
  const user = ref<User | null>(null);
  const isInitialized = ref(false);
  const isLoading = ref(false);

  // Getters:
  const isAuthenticated = computed(() => user.value !== null);

  // Actions:
  // Called once at app startup. Never throws: "not logged in" is a valid outcome.
  async function init(): Promise<void> {
    if (isInitialized.value) return;
    try {
      await authApi.fetchCsrf();
      user.value = await authApi.me();
    } catch (error) {
      if (!axios.isAxiosError(error) || ![401, 403].includes(error.response?.status ?? 0)) {
        console.error("Auth init failed:", error);
      }
      user.value = null;
    } finally {
      isInitialized.value = true;
    }
  }

  // Errors (e.g. 400 invalid credentials) propagate so the form can display them:
  async function login(payload: LoginPayload): Promise<void> {
    isLoading.value = true;
    try {
      user.value = await authApi.login(payload);
    } finally {
      isLoading.value = false;
    }
  }

  async function logout(): Promise<void> {
    isLoading.value = true;
    try {
      await authApi.logout();
    } finally {
      user.value = null; // Even if the request fails, drop local state.
      isLoading.value = false;
    }
  }

  return { user, isInitialized, isLoading, isAuthenticated, init, login, logout };
});
```

- [ ] 1A.5) What the back-end must provide:
xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx

---
## 2) State manager setup:
It's crucial your state manager to be installed and integrated from now one::
- Using Pinia: [/javascript/web-development/frontend/vue/component-libraries/pinia/1-overview-how-to-create-data](/javascript/web-development/frontend/vue/component-libraries/pinia/1-overview-how-to-create-data.md)

---

Done.