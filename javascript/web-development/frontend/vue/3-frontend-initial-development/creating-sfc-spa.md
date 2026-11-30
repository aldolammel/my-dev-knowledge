#### JavaScript > Front-end > Vue > Initial development
# Creating a SFC as View (for SPA only)

---
## Before:
- What's SPA: [/javascript/web-development/frontend/vue/vue-knowledge/vue-application-architecture](/javascript/web-development/frontend/vue/vue-knowledge/vue-application-architecture.md)
- What's *View* (for Vue): [/javascript/web-development/frontend/vue/vue-knowledge/sfc-view](/javascript/web-development/frontend/vue/vue-knowledge/sfc-view.md)

---
## 1) Where to create the SFC:
In `/frontend/src/views/one-sub-folder/NameHereView.vue` (that 'View' as suffix before the extension is a convention!)

Sub-folders logic:
- `/public/` for all views that everyone can visit.
- `/logged/` for those views that only authenticated users can access.
- `/sys/` for views that are system response of something.

---
## 2) Simple view (minimal):
Using [Composition API](/javascript/web-development/frontend/vue/3-frontend-initial-development/component-approaches.md) approach:
```html
<script setup lang="ts">
// Components:
// Reserved space...
  
// Custom HTML <head>:
// Reserved space...
</script>

<template>
	<h1>My minimal view</h1>
	<p>2001-2004 © MyLan.com.br - The best lan parties in Southern Brazil</p>
</template>
  
<style scoped></style>
```

---
## 3) Adding a title and description SEO-friendly:
3.1) You need Vue-Unhead dependency: [/javascript/web-development/frontend/vue/component-libraries/unhead/\_install](/javascript/web-development/frontend/vue/component-libraries/unhead/_install.md)
3.2) Integrate it for SPA architecture: [/javascript/web-development/frontend/vue/component-libraries/unhead/architecture-spa-integrations](/javascript/web-development/frontend/vue/component-libraries/unhead/architecture-spa-integrations.md)

---
## 4) Adding a route for this view:
- 4.1) Refactor your `/frontend/src/router/index.ts` (or `.js`) as needed: [/javascript/web-development/frontend/vue/z-example-structure/aldolammel-style/spa/project_root_using_ts/frontend/src/router/index.ts](/javascript/web-development/frontend/vue/z-example-structure/aldolammel-style/spa/project_root_using_ts/frontend/src/router/index.ts)
- 4.2) (If applicable) Only for TypeScript projects, declare the types you are using in router: [/javascript/web-development/frontend/vue/z-example-structure/aldolammel-style/spa/project_root_using_ts/frontend/src/types/vue-router.ts](/javascript/web-development/frontend/vue/z-example-structure/aldolammel-style/spa/project_root_using_ts/frontend/src/types/vue-router.ts)

==Important==
Avoid nested routes for your views hierarchies: [/javascript/web-development/frontend/vue/3-frontend-initial-development/nested-routes-vs-parent-sfc](/javascript/web-development/frontend/vue/3-frontend-initial-development/nested-routes-vs-parent-sfc.md)

---
## 5) Adding a navigation menu:
[/javascript/web-development/frontend/vue/3-frontend-initial-development/creating-a-menu](/javascript/web-development/frontend/vue/3-frontend-initial-development/creating-a-menu.md)

---
## 6) (If applicable) Checking if user logged or not to build specific code blocks:
**Before:**
- If the project doesn't no when an user is authenticated: [/javascript/web-development/frontend/vue/3-frontend-initial-development/authentication-simulator](/javascript/web-development/frontend/vue/3-frontend-initial-development/authentication-simulator.md)

**Then:**
- Just import the `useAuth()` function in the current view and define it as a constant bool:
```html
<script setup lang="ts">
// Bringing the data if user is logged:
import { useAuth } from "@/composables/useAuth";
const { isAuthenticated } = useAuth();

// ...
</script>

<template>
	<!-- ... --> 
	
	<template v-if="isAuthenticated">
		<h1>I'm logged</h1>
	</template>
	
	<template v-else>
		<h1>My minimal view</h1>
	</template>
	
	<p>2001-2004 © MyLan.com.br - The best lan parties in Southern Brazil</p>
	
	<!-- ... --> 
</template>
  
<style scoped></style>
```

---
## X) Test it:
[/javascript/web-development/frontend/vue/vue-knowledge/_running-app](/javascript/web-development/frontend/vue/vue-knowledge/_running-app.md)

Done.

---




