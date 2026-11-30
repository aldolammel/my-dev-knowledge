#### JavaScript > Front-end > Vue > Components & Libraries > Vue Router
# Vue Router: `meta` (IN CONSTRUCTION, NOT RELIABLE YET)

---
## Before:
- Assuming you already installed and integrated Vue Router in your SPA app: [/javascript/web-development/frontend/vue/component-libraries/vue-router/\_install](/javascript/web-development/frontend/vue/component-libraries/vue-router/_install.md)

---

In Vue Router, every route can carry extra information called `meta`. Think of it as a *sticky note* attached to a route. Vue Router doesn't use `meta` itself, but the app front-end's code can read it later to decide things.

E.g., in `/frontend/src/router/index.ts:`
```ts
{
	path: "about",
	name: "About",
	component: () => import("@/views/public/AboutView.vue"),
	meta: { somethingToShare: "bool_var_as_string_for_example" }          // <<<--------------------
}
```
The `meta` here says: "this page uses menu style `ReaderMenu`".

---
## 1) Think about this:
In this example, xxxxxxxxxxxxxxxxxxxx as data to attach in `meta`, but it could be any extra data.

| What | Where it's used | What it shows |
| ---- | --------------- | ------------- |
| xxxx | xxxxxx          | xxxxxx        |


---
## 2) Declaring your `meta` meanings:

**Before:**
- I'm using TypeScript version only (much simpler), but it's totally possible to use pure JavaScript even though the logic is a bit different and I **won't** work here now.

In `/frontend/src/types/vue-router.d.ts`:
```ts
// REMINDER:
// 1: This file doesn't run anything, just teaches TS what's allowed inside meta!
// 2: TS auto-import this where the declared-module below is called, so no additional import needed!

import "vue-router";

// Declared module:
declare module "vue-router" {
    interface RouteMeta {
        //...
        whatUserRole?: "admin" | "editor";
    }
}
```
- That `?` means the property is optional, so routes can omit it, meanwhile those `|` are only [OR operator](/javascript/js-knowledge/operators/or.md).
- `"admin" | "editor"`: this line means that if you do set it, the value must be exactly one of those strings; anything else is a TypeScript error.

---
## 3) Calling your `meta` in routes:
E.g., in `/frontend/src/router/index.ts:`
```ts
{
	path: "",
	name: "Home",
	component: () => import("@/views/public/HomeView.vue"),
	meta: { whatUserRole: "admin" },
},
{
	path: "about",
	name: "About",
	component: () => import("@/views/public/AboutView.vue"),
	meta: { whatUserRole: "editor" },
},
{
	path: "terms-of-use",
	name: "Terms",
	component: () => import("@/views/public/TermsView.vue"),
	// no meta.whatUserRole because it's optional!
},
```

---
## 4) xxxxxxxxxxxxxxxxxxxxx



---




