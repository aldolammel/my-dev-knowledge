#### Dev concepts
# Single-File Component (SFC)

---

In web development, *SFC* most commonly stands for **Single-File Component** (popularized by [Vue.js](/javascript/web-development/frontend/vue/vue-knowledge/_about.md)), is a file that works as a HTML, JavaScript, and CSS (or variants) simultaneously (like `.vue` or `.svelte` extension).

In other words, for example, a Vue SFC is a `.vue` file that encapsulates a component's template, logic, and styles.

A SFC can be a lone-wolf file or be composed by infinite others SFC as part of its content:
![](/concepts-dev/z_imgs/sfc-on-vue.png)

---
## Core Parts of every SFC:
- **`<template>`:** Defines the HTML structure and declarative UI bindings.
- **`<script>`:** Holds component state, props, lifecycle hooks, and logic (often using `<script setup>`).
- **`<style>`:** Defines CSS; adding `scoped` limits styles to that specific component.

E.g. a `.vue` file:
```html
<script>
	// logic
</script>

<template>
	<!-- HTML stuff -->
</template>

<style scoped>
	/* CSS (or its variants) stuff */
</style>
```

---



