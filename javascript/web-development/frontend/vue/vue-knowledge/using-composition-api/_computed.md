#### JavaScript > Front-end > Vue > Composition API approach
# Computed Properties in Composition API

---
## Before:
- What is Computed Properties: [/javascript/web-development/frontend/vue/vue-knowledge/4-computed-vs-methods](/javascript/web-development/frontend/vue/vue-knowledge/4-computed-vs-methods.md)

---

E.g. in a vue component file:

## Composition API using *Syntactic Sugar* style (recommended):
That's a smarter code style because it's much more direct and flexible.
```html
<script setup>
import { ref, computed } from "vue";

const count = ref(0);
const doubleCount = computed(() => count.value * 2);

function increment() {
  count.value++;
}
</script>
```
### Other style
Similar what you do in *Options API*, but with `setup()` that replace all options sections (data, computed, methods, lifecycle hooks, etc), making to be need the `ref()` usage:
```html
<script>
import { ref, computed } from "vue";

export default {
  setup() {
    const count = ref(0);
    const doubleCount = computed(() => count.value * 2);

    function increment() {
      count.value++;
    }

    return {
      count,
      doubleCount,
      increment,
    };
  },
};
</script>
```

>> Using Computed Properties to acess VueX store:
        /javascript/web-development/frontend/Vue/3-component-libraries/vuex/computed-properties.txt


## Examples:
Composition API: Computed: [/javascript/web-development/frontend/vue/vue-knowledge/using-composition-api/\_computed](/javascript/web-development/frontend/vue/vue-knowledge/using-composition-api/_computed.md)

