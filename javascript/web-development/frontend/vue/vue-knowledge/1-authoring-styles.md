#### JavaScript > Front-end > Vue
# Authoring styles: *Composition API* and *Options API*

---

In Vue 3, *Options API* and *Composition API* are two different *authoring styles* for writing component logic. Both compile to the same underlying reactivity system and can even be used together in the same project.

---
## Options API:
Organizes component code by *option type* (`data`, `computed`, `methods`, lifecycle hooks like `mounted`).

- **Best for:** Small-to-medium components, quick prototypes, or teams coming from Vue 2.
- **Trade-off:** Logic for a single feature gets split across `data`, `computed`, `methods`, and hooks as a component grows.

E.g.
```html
<script>
export default {
  data() {
    return { count: 0 }
  },
  computed: {
    doubled() {
      return this.count * 2
    }
  },
  methods: {
    increment() {
      this.count++
    }
  },
  mounted() {
    console.log('Mounted')
  }
}
</script>
```
In SFC, the order of the layers should be:
1. `<template>`
2. `<script>`
3. `<style>`

**Examples:**
- [/javascript/web-development/frontend/vue/vue-knowledge/using-options-api/\_example-1.vue](/javascript/web-development/frontend/vue/vue-knowledge/using-options-api/_example-1.vue)
- [/javascript/web-development/frontend/vue/vue-knowledge/using-options-api/\_example-2.vue](/javascript/web-development/frontend/vue/vue-knowledge/using-options-api/_example-2.vue)

---
## Composition API:
Organizes component code by *logical concern* using reactive primitives (`ref`, `reactive`, `computed`) and lifecycle hooks inside `<script setup>` or `setup()`. It's use `ref()` only for primitives, `reactive()` only for objects.

- **Best for:** Large or complex components, reusable stateful logic (composables), and TypeScript inference.
- **Trade-off:** Requires choosing between `ref` (`.value` in JS) and `reactive`, and designing your own code structure rather than following fixed options.

E.g.
```html
<script setup>
import { ref, computed, onMounted } from 'vue'

const count = ref(0)
const doubled = computed(() => count.value * 2)

function increment() {
  count.value++
}

onMounted(() => {
  console.log('Mounted')
})
</script>
```
In SFC, the order of the layers should be:
1. `<script>`
2. `<template>`
3. `<style>`

**Examples:**
- [/javascript/web-development/frontend/vue/vue-knowledge/using-composition-api/\_example-1.vue](/javascript/web-development/frontend/vue/vue-knowledge/using-composition-api/_example-1.vue)
- [/javascript/web-development/frontend/vue/vue-knowledge/using-composition-api/\_example-2.vue](/javascript/web-development/frontend/vue/vue-knowledge/using-composition-api/_example-2.vue)

---



