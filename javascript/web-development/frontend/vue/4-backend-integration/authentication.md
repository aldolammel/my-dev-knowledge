#### JavaScript > Front-end > Vue > Developing > Integration
# Authentication

---
## Before:
- [x] Assuming you already completed the basic Axios integration on Vue: [/javascript/web-development/frontend/vue/component-libraries/axios/\_integration-with-vue](/javascript/web-development/frontend/vue/component-libraries/axios/_integration-with-vue.md)
- [x] Assuming your *state management* solution is or will be Pinia (don't worries about it right now).
- [x] Assuming your project has a back-end and its development is considerably further along than the front-end (because you'll need the back-end team support).
- [x] Case you just need the simplest authentication solution just for the initial development of the front-end: [/javascript/web-development/frontend/vue/3-frontend-initial-development/authentication-simulator](/javascript/web-development/frontend/vue/3-frontend-initial-development/authentication-simulator.md)

---
## 1) Setup the authentication strategy of the project:

- [ ] Which authentication strategy this project must follow (it should be explicit on the [TTD](/web-development/document-templates/tdd.md)):
	- 1A) [Session](/concepts-dev/session.md) + [CSRF cookies](/concepts-dev/csrf.md) (great choice for regular SPA and MPA projects) (Pinia is require too).
	- 1B) or DRF Token auth (built into DRF) - SOON...
	- 1C) or JWT. - SOON...

.....................................

### 1A) Session + CSRF cookies (Pinia is required too)
- [ ] Before: make sure you understand the work-flow: [/javascript/web-development/frontend/vue/3-frontend-initial-development/authentication-workflow](/javascript/web-development/frontend/vue/3-frontend-initial-development/authentication-workflow.md)

- [ ] 1A.1) Make sure Pinia is basically integrated: [/javascript/web-development/frontend/vue/component-libraries/pinia/\_integration](/javascript/web-development/frontend/vue/component-libraries/pinia/_integration.md)

- [ ] 1A.2) Use an Axios dedicated instance to set the authentication strategy on the front-end, in `/frontend/src/api/http.ts` (or `.js`):
```ts
//...

export const http = axios.create({
    //...
    
	// Authentication strategy - Back-end session + CSRF (cookie-based auth):
	withCredentials: true,
	withXSRFToken: true,
	xsrfCookieName: "csrftoken",
	xsrfHeaderName: "X-CSRFToken",
});
```

- [ ] 1A.3) Request the *AUTH API CONTRACT* to *Back-end Team* - Which endpoints they got for the user authentication. The example below, you can partially build up looking to the project's [sitemap](/web-development/document-templates/sitemap.md):

| Method | Endpoint                                | On sitemap                            | Auth | Request body                                                                             | Success                                                       | Errors ([http status codes](/concepts-dev/http-status-code.md))                    |
| ------ | --------------------------------------- | ------------------------------------- | ---- | ---------------------------------------------------------------------------------------- | ------------------------------------------------------------- | ---------------------------------------------------------------------------------- |
| GET    | `/api/accounts/csrf/`                   | none (app boot)                       | No   | none                                                                                     | `204 No Content`, sets the `csrftoken` cookie                 | none expected                                                                      |
| POST   | `/api/accounts/login/`                  | Login > Login form                    | No   | `{ username, password }`                                                                 | `200 OK`, `User` JSON, sets the `sessionid` cookie (HttpOnly) | `400` invalid or missing fields, wrong credentials, `403` CSRF failure             |
| POST   | `/api/accounts/logout/`                 | Profile menu > Log out                | Yes  | none                                                                                     | `204 No Content`, session invalidated                         | `401` no session, `403` CSRF failure                                               |
| GET    | `/api/accounts/me/`                     | none (app boot, router guard)         | Yes  | none                                                                                     | `200 OK`, `User` JSON                                         | `401` not authenticated                                                            |
| POST   | `/api/accounts/register/`               | Create account > Registration         | No   | `{ username, email, password, password_confirm, lang_ui, lang_writing, accepted_terms }` | `201` `{ detail }` (confirmation email sent)                  | `400` field errors                                                                 |
| POST   | `/api/accounts/email/confirm/`          | E-mail successfully confirmed         | No   | `{ uid, token }`                                                                         | `200` `{ detail }`                                            | `400` invalid or expired token                                                     |
| POST   | `/api/accounts/password/reset/`         | Password forgotten > Confirming email | No   | `{ email }`                                                                              | `204` (always, to avoid revealing which emails exist)         | `400` malformed email                                                              |
| POST   | `/api/accounts/password/reset/confirm/` | Password reset email link             | No   | `{ uid, token, new_password }`                                                           | `204`                                                         | `400` invalid token or weak password                                               |
| POST   | `/api/accounts/password/change/`        | Edit profile > Change password        | Yes  | `{ current_password, new_password }`                                                     | `204`                                                         | `400` wrong current password or weak new one, `401` no session, `403` CSRF failure |
| POST   | `/api/accounts/email/change/`           | Edit profile > Change email           | Yes  | `{ new_email, password }`                                                                | `202` `{ detail }` (confirmation sent to the new address)     | `400` wrong password or invalid email, `401`, `403`                                |
| POST   | `/api/accounts/account/delete/`         | Delete account > Requesting           | Yes  | `{ password }`                                                                           | `202 { detail }` (deletion requested)                         | `400` wrong password, `401`, `403`                                                 |

- [ ] 1A.4) Confirm with the *Back-end Team* - Which data, data-type, and visibility should the front-end be ready. Tip: check the [ERD](/web-development/document-templates/erd.md), [TDD](/web-development/document-templates/tdd.md), and *Art Design* of the product too. E.g.:

| Field      | Class       | What type front-end must deal with                              | Visible to other users |
| ---------- | ----------- | --------------------------------------------------------------- | ---------------------- |
| username   | User        | string                                                          | Yes?                   |
| email      | User        | string                                                          | No?                    |
| avatar     | UserProfile | Absolute URL or relative path, and whether it can be null?      | Yes?                   |
| created_at | UserProfile | Date format (ISO 8601 strings in UTC like 2026-11-30T23:13:00Z) | Yes?                   |
| ...        | ...         | ...                                                             | ...                    |

- [ ] 1A.5) (If applicable) Case TypeScript, declare the authentication types in `/frontend/src/types/auth.ts`. Project's documentation like [ERD](/web-development/document-templates/erd.md), [TDD](/web-development/document-templates/tdd.md) maybe help you to identify the fields.
E.g. basic case:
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
How to build more type declarations for TypeScript: [/javascript/js-knowledge/ts-knowledge/declaring-types](/javascript/js-knowledge/ts-knowledge/declaring-types.md)

- [ ] 1A.6) Add a new constant in `/frontend/src/consts.ts` (or `.js`):
```ts
export const ACCOUNTS_API_BASE_PATH = "api/accounts/";
```

- [ ] 1A.7) API layer in `/frontend/src/api/auth.ts`:
```ts
// API layer encapsulation: Centralizes authentication endpoint paths and TypeScript request/response types (LoginPayload, User) so Pinia stores or components don't hardcode URLs or raw HTTP calls.

import { http } from "@/api/http";  // Dont use `import axios from "axios"` if you're working with a dedicated instance (http.ts) ;)!
import type { LoginPayload, User } from "@/types/auth";
import { ACCOUNTS_API_BASE_PATH } from "@/consts";

export const authApi = {
  // Makes BACK-END set the `csrftoken` cookie (needed before any unsafe request):
  async fetchCsrf(): Promise<void> {
    await http.get(`${ACCOUNTS_API_BASE_PATH}auth/csrf/`);
  },

  async login(payload: LoginPayload): Promise<User> {
    const { data } = await http.post<User>(`${ACCOUNTS_API_BASE_PATH}auth/login/`, payload);
    return data;
  },

  async logout(): Promise<void> {
    await http.post(`${ACCOUNTS_API_BASE_PATH}auth/logout/`);
  },

  async me(): Promise<User> {
    const { data } = await http.get<User>(`${ACCOUNTS_API_BASE_PATH}auth/me/`);
    return data;
  },
};
```

- [ ] 1A.8) Setup store, and using Pinia benefits as project's states manager, do it in `/frontend/src/stores/auth.ts`:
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

- [ ] 1A.9) Creating the `useAuth` composable , in `/frontend/src/composables/useAuth.ts`:
```ts
import { storeToRefs } from "pinia";
import { useAuthStore } from "@/stores/auth";

export function useAuth() {
	/* This reusable function acts as a reactive bridge between your Pinia authentication store (useAuthStore) and Vue components, exposing 'isAuthenticated' and 'user' as standalone reactive 'Ref's.*/
	const authStore = useAuthStore();
	const { isAuthenticated, user } = storeToRefs(authStore);
	  
	return { isAuthenticated, user };
}
```

- [ ] 1A.10) (If applicable) Case you used the [authentication simulation solution](/javascript/web-development/frontend/vue/3-frontend-initial-development/authentication-simulator.md) before, make sure you delete the environment var called `VITE_LOCAL_FAKE_USER_LOGGED` (or similar) in `/frontend/.env` (or similar).

- [ ] 1A.11) Configuring Pinia to deal with sessions, in `/frontend/src/main.ts` (or `.js`):
```js
// Importing:
// ...
import { useAuthStore } from "@/stores/auth";

// Declarations:
// ...

// Installing Vue plugins - part 1/2:
// ...

// Restoring session before router's first navigation (so guards know the user):
// For SPA products, keep it right before the Router use!
// DEV INFO: if it's placed after router, the navigation becomes not reliable, specially about the Guards actions.
await useAuthStore(pinia).init();

// Installing Vue plugins - part 2/2:
// E.g. app.use(router);

// ...
```

---
## 2) Setting up the components (UI) for login and logout:

- [ ] 2.1) In the SFC where the login form lives, do it (considering the login is composed by `username` + `password` fields):
```html
<script setup lang="ts">
import { ref } from "vue";
import axios from "axios";
import { useSeoMeta } from "@unhead/vue";
import { useRoute, useRouter } from "vue-router";
import { useAuthStore } from "@/stores/auth";

//...

// Declarations:
const authStore = useAuthStore();
const route = useRoute();
const router = useRouter();
const username = ref("");
const password = ref("");
const errorMessage = ref("");

async function submitLogin(): Promise<void> {
	errorMessage.value = "";
	
	try {
		await authStore.login({
			username: username.value,
			password: password.value,
		});
	} catch (error: unknown) {
		if (axios.isAxiosError<{ detail?: string }>(error)) {
			errorMessage.value =
				error.response?.data?.detail ??
				(error.response
					? "Login failed. Check your username and password."
					: "Unable to connect. Please try again.");
		} else {
			console.error("Login failed:", error);
			errorMessage.value = "An unexpected error occurred. Please try again.";
		}
		return;
	}
	
	const redirect = route.query.redirect;
	const destination =
		typeof redirect === "string" && redirect.startsWith("/") && !redirect.startsWith("//")
			? redirect
			: { name: "HomeLogged" };
	
	await router.replace(destination);
}
</script>

<template>
	<form @submit.prevent="submitLogin">
		<label for="username">Username:</label><br />
		<input
			id="username"
			v-model.trim="username"
			name="username"
			type="text"
			autocomplete="username"
			required
			:disabled="authStore.isLoading"
		/><br />
		<br />
		<label for="password">Password:</label><br />
		<input
			id="password"
			v-model="password"
			name="password"
			type="password"
			autocomplete="current-password"
			required
			:disabled="authStore.isLoading"
		/><br />
		<p v-if="errorMessage" role="alert">{{ errorMessage }}</p>
		<button type="submit" :disabled="authStore.isLoading">
			{{ authStore.isLoading ? "Logging in..." : "Log in" }}
		</button>
	</form>
</template>
```

- [ ] 2.2) Create a composable for logout: `/frontend/src/composables/useLogout.ts`:
```ts
import { useRouter } from "vue-router";
import { useAuthStore } from "@/stores/auth";

export function useLogout() {
	const authStore = useAuthStore();
	const router = useRouter();
	
	async function logout(): Promise<void> {
		await authStore.logout();
		await router.replace({ name: "Login" });
	}
	
	return { logout };
}
```

- [ ] 2.3) In all SFC where the logout link/button is needed:
```html
<script setup lang="ts">
import { useLogout } from "@/composables/useLogout";

// Declarations:
const { logout } = useLogout();
</script>

<template>
	<!-- For <button> tag -->
	<button type="button" @click="handleLogout">Logout</button>
	<!-- For <a> tag -->
	<a href="#" @click.prevent="handleLogout">Logout</a>
</template>
```

---

Done.

---
## Printing the username:
[/javascript/web-development/frontend/vue/4-backend-integration/printing-username](/javascript/web-development/frontend/vue/4-backend-integration/printing-username.md)






