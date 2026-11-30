#### JavaScript > Front-end > Vue > Initial development
# Creating a SFC as Layout

---
## Before:
- What's *Layout* (for Vue): [/javascript/web-development/frontend/vue/vue-knowledge/sfc-layout](/javascript/web-development/frontend/vue/vue-knowledge/sfc-layout.md)
- For simple project's product like small [B2B or B2C](/concept-business/business-transaction-models.md) apps, ask your future self if layouts are too much for this project. Small projects are absolutely well supported by just the `/frontend/src/App.vue` file as the main layout. Otherwise, if you are working with no so simple app where you got public views/pages, and authenticated ones too, maybe you should work with dedicated layouts (`/frontend/src/layouts/*.vue` files).

---

Layouts can be used by SPA and MPA architectures.

---
## Simple layout (minimal):
Using [Composition API](/javascript/web-development/frontend/vue/3-frontend-initial-development/component-approaches.md) approach.

**For SPA:**
```html
<script setup lang="ts">
// Components:
// Reserved space...
  
// Custom HTML <head>:
// Reserved space...
</script>

<template>
	<h1>My Website Title</h1>
	
	<!-- /views/public/*.vue loads here: -->
	<RouterView />
	
	<footer>2031 © MyWebSite.com</footer>
</template>
  
<style scoped></style>
```
Real use: [/javascript/web-development/frontend/vue/z-example-structure/aldolammel-style/spa/project_root_using_ts/frontend/src/layouts/PublicLayout.vue](/javascript/web-development/frontend/vue/z-example-structure/aldolammel-style/spa/project_root_using_ts/frontend/src/layouts/PublicLayout.vue)

**For MPA:**
```html
<script setup lang="ts">
// Components:
// Reserved space...
  
// Custom HTML <head>:
// Reserved space...
</script>

<template>
	<h1>My Website Title</h1>
	
	<!-- /pages/.../*.vue loads here: -->
	<_???????????????????????????????????_ />
	
	<footer>2031 © MyWebSite.com</footer>
</template>
  
<style scoped></style>
```
Real use: [/javascript/web-development/frontend/vue/z-example-structure/aldolammel-style/mpa/project_root_using_ts/frontend/src/layouts/PublicLayout.vue](/javascript/web-development/frontend/vue/z-example-structure/aldolammel-style/mpa/project_root_using_ts/frontend/src/layouts/PublicLayout.vue)

---
## Using layout for authenticated views/pages:
Before:
- Assuming you already implemented, at least, the initial authentication for tests purposes: [/javascript/web-development/frontend/vue/3-frontend-initial-development/authentication-simulator](/javascript/web-development/frontend/vue/3-frontend-initial-development/authentication-simulator.md)

Make sure your layout for logged pages or views has the `requiresAuth: true` as its `meta` in its route (`/frontend/src/router/index.ts`):
```ts
//...
{
	path: "/",
	component: () => import("@/layouts/LoggedLayout.vue"),
	meta: { requiresAuth: true },  // <<<<------------------------------
	children: [
		//...
	]
}
//...
```
- It avoids the necessity to set the same `meta` for every view/page nested in the layout's route.
- A real case: [/javascript/web-development/frontend/vue/z-example-structure/aldolammel-style/spa/project_root_using_ts/frontend/src/router/index.ts](/javascript/web-development/frontend/vue/z-example-structure/aldolammel-style/spa/project_root_using_ts/frontend/src/router/index.ts)

---
## Useful conditionals:
[/javascript/web-development/frontend/vue/3-frontend-initial-development/useful-conditionals](/javascript/web-development/frontend/vue/3-frontend-initial-development/useful-conditionals.md)






