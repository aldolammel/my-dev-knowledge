#### JavaScript > Front-end > Vue > Initial development
# Creating a menu

---
## Before:
- Assuming you are using Vite as your build-tool with its `@` path builder benefits: [/javascript/build-tools/vite/\_install](/javascript/build-tools/vite/_install.md)
- Assuming you have some kind of sitemap of your app: [/web-development/document-templates/sitemap](/web-development/document-templates/sitemap.md)

---
## 1) (If applicable) For SPA, create front-end routes:
There's no menu with no links. So in `/frontend/src/router/index.ts` check if you already have all routes corresponding for all predicted pages in the project sitemap. 
	- Refactor your `/frontend/src/router/index.ts` (or `.js`) as needed: [/javascript/web-development/frontend/vue/z-example-structure/aldolammel-style/spa/project_root_using_ts/frontend/src/router/index.ts](/javascript/web-development/frontend/vue/z-example-structure/aldolammel-style/spa/project_root_using_ts/frontend/src/router/index.ts).
	- (If applicable) Only for TypeScript projects, declare the types you are using in router: [/javascript/web-development/frontend/vue/z-example-structure/aldolammel-style/spa/project_root_using_ts/frontend/src/types/vue-router.ts](/javascript/web-development/frontend/vue/z-example-structure/aldolammel-style/spa/project_root_using_ts/frontend/src/types/vue-router.ts)

---
## 2) Simple nav-menu (minimal)
In `/frontend/src/components/navigation/MainMenu.vue` (that 'Menu' as suffix before the extension is a convention). Two approaches using [Composition API](/javascript/web-development/frontend/vue/3-frontend-initial-development/component-approaches.md) approach.

**For SPA:**
Using [Vue Router](/javascript/web-development/frontend/vue/component-libraries/vue-router/_about.md)(required for SPA) as dependency:
```html
<script setup lang="ts"></script>

<template>
	<ul>
		<li><RouterLink :to="{ name: 'Home' }">Welcome</RouterLink></li>
		<li><RouterLink :to="{ name: 'About' }">About Us</RouterLink></li>
	</ul>
</template>
  
<style scoped></style>
```
Those `:` before argument `to` means `v-bind`: [/javascript/web-development/frontend/vue/vue-knowledge/directive-v-bind](/javascript/web-development/frontend/vue/vue-knowledge/directive-v-bind.md)

**For MPA:**
```html
<script setup lang="ts">
// Components:
import MainMenu from "@/components/navigation/MainMenu.vue";
</script>

<template>
	<ul>
		<li><RouterLink to="/">Welcome</RouterLink></li>
		<li><RouterLink to="/about">About Us</RouterLink></li>
	</ul>
</template>
  
<style scoped></style>
```

---
## 3) (If applicable) Checking if user logged or not to build specific code blocks:
**Before:**
- If the project doesn't no when an user is authenticated: [/javascript/web-development/frontend/vue/3-frontend-initial-development/authentication-simulator](/javascript/web-development/frontend/vue/3-frontend-initial-development/authentication-simulator.md)

**Then:**
- Just import the `useAuth()` function in the current view and define it as a constant bool:
```html
<script setup lang="ts">
// Bringing the data if user is logged:
import { useAuth } from "@/composables/useAuth";
const { isAuthenticated } = useAuth();

// Components:
// ...
</script>

<template>
	<template v-if="isAuthenticated">
		<p>You are a logged user!</p>
	</template>
	<template v-else>
		<p>Visitor, you can register in our service.</p>
	</template>
</template>
  
<style scoped></style>
```

---
## 4) Applying the menu in a layout:
This method will propagate the menu for all views (SFC-SPA) or pages (SFC-MPA) that are using that layout.
In `/frontend/src/layouts/publicLayout.vue`:
```html
<script setup lang="ts">
// Components:
import MainMenu from "@/components/navigation/MainMenu.vue";
</script>

<template>
	<MainMenu /> <!-- <<<<----------- -->
</template>

<style scoped></style>
```
### Or applying it directly in a view/page:
**For SPA views:**
E.g. in `/frontend/src/views/public/HomeView.vue`):
```html
<script setup lang="ts">
// Components:
import MainMenu from "@/components/navigation/MainMenu.vue";
</script>

<template>
	<MainMenu /> <!-- <<<<----------- -->
</template>

<style scoped></style>
```
**Or for MPA pages:**
 E.g. in `/frontend/src/pages/home/HomePage.vue`: exactly the same SFC code used above for SPA.
 
---
## 5) Creating smart conditions for menus in views/pages/layouts:
You can load or unload specific components in your layout/view/page using conditionals like these ones: [/javascript/web-development/frontend/vue/3-frontend-initial-development/useful-conditionals](/javascript/web-development/frontend/vue/3-frontend-initial-development/useful-conditionals.md)

---
## 6) (If applicable) Sending more data for your menu using the app router:
- **For SPA:** [/javascript/web-development/frontend/vue/component-libraries/vue-router/using-meta-extra-data](/javascript/web-development/frontend/vue/component-libraries/vue-router/using-meta-extra-data.md)
- **For MPA:** Soon...

---

Done.

