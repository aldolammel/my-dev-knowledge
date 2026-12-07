#### JavaScript > Front-end > Vue > Composition API approach
# Methods in Composition API

---
## Before:
- What is Computed Properties: [/javascript/web-development/frontend/vue/vue-knowledge/4-computed-vs-methods](/javascript/web-development/frontend/vue/vue-knowledge/4-computed-vs-methods.md)

---

Unlike the [Options API's methods](/javascript/web-development/frontend/vue/vue-knowledge/using-options-api/_methods.md), *Composition API* doesn't work with a dedicated *methods option*. Instead, you simply declare regular JavaScript functions within the `setup()` function or adding `setup` into the `<script>` tag: `<script setup>`. 

Methods VS Computed: [/javascript/web-development/frontend/vue/vue-knowledge/4-computed-vs-methods](/javascript/web-development/frontend/vue/vue-knowledge/4-computed-vs-methods.md)

---
## Composition API using *Syntactic Sugar* style (recommended):
That's a smarter code style because it's much more direct and flexible.
```html
<script setup>
const handleClick = () => {
  console.log("Button clicked");
};
</script>
```
### Other style
Similar what you do in *Options API*, but with `setup()` that replace all options sections (data, computed, methods, lifecycle hooks, etc), making to be need the `ref()` usage:
```html
<script>
export default {
  setup() {
    function handleClick() {
      console.log("Button clicked");
    }

    return {
      handleClick,
    };
  },
};
</script>
```

---

## Examples:
Composition - Methods: [/javascript/web-development/frontend/vue/vue-knowledge/using-composition-api/\_methods](/javascript/web-development/frontend/vue/vue-knowledge/using-composition-api/_methods.md)

## Example 2:
[/javascript/web-development/frontend/vue/vue-knowledge/using-composition-api/z-examples/adding-and-removing-things-by-form/scripts.js](/javascript/web-development/frontend/vue/vue-knowledge/using-composition-api/z-examples/adding-and-removing-things-by-form/scripts.js)
