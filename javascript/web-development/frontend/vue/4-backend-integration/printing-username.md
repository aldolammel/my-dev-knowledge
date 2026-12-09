#### JavaScript > Front-end > Vue > Developing > Integration
# Printing a username

---
## Before:
- Assuming you completed the authentication integration: [/javascript/web-development/frontend/vue/4-backend-integration/authentication](/javascript/web-development/frontend/vue/4-backend-integration/authentication.md)
- Assuming you are using [Composition API with Syntactic Sugar](/javascript/web-development/frontend/vue/vue-knowledge/1-authoring-styles.md), otherwise adapt the code style for your taste.
- Assuming you are using TypeScript, otherwise, adapt the code for JS.

---
## 1) Creating a *prop* called `username`:
You can do it in the `/frontend/src/App.vue` or in a layout like `/frontend/src/layouts/LoggedLayout.vue`, depends where you need to print the username. I am doing in the main SFC (`App.vue`):
```html
<script setup lang="ts">
// Creating a reactive, read-only value derived from other reactive data, and Vue auto-updates it when its dependencies change:
import { computed } from "vue";
// Imports useAuthStore() func where the back-end authenticates the user, and Pinia holds the user info to the front-end:
import { useAuthStore } from "@/stores/accounts";
// Declaring the auth instance:
const auth = useAuthStore();

// Reading the username from "auth.user":
const usernameValue = computed(() => auth.user?.username ?? null); // "?." prevents an error if auth.user is null or undefined!
// It's crucial declare "usernameValue" as a computed() function istead of just a regular var because the variable need to keep its value updated in real-time once the user, for example, logs out and the app (that has no refresh) needs to know if something has changed.
</script>

<template>
	<!-- Where all layouts will be loaded: -->
	<RouterView :username="usernameValue" /> 
	<!-- Once you've created the prop "username", placing it here above, username can be called by every child component of App.vue (basically all SFCs)! -->
</template>
```

---
## 2) Calling the *prop* `username` in a child component:
As you got the prop, call it in any `App.vue`'s child, so in this example, it's the `/frontend/src/layouts/LoggedLayout.vue`:
```html
<script setup lang="ts">
// Components:
import MainMenu from "@/components/navigation/MainMenu.vue";

// From the parent:
// Don't forget you ALWAYS request to the parent what prop you wanna use in the current child component:
defineProps<{ username: string | null }>();
</script>

<template>
	<!-- Once I don't need to print the username in this current SFC, I will send the info to another child: -->
	<MainMenu :username="username" />
</template>
```
Same logic again in the `/frontend/src/components/navigation/MainMenu.vue`:
```html
<script setup lang="ts">
// From the parent:
defineProps<{ username: string | null }>();
</script>

<template>
	<p>{{ username }}</p>
</template>
```

---

Done.

---
