#### JavaScript > Front-end > Vue > Functions
#  Methods VS Computed

---

Basically, both are [functions](/concepts-dev/oop-class-function.md) that do the same - updating data on the page -, but:

---
## Methods:
They are functions defined inside `<scritp>`. They are used to perform specific tasks, such as responding to user interactions (e.g., clicks), processing data, or executing any custom JS logic. Methods can be called directly in your Vue templates or elsewhere in a component (SFC).

- Each interaction the methods are recalculated.
- Best for actions or logic that run on user interaction or lifecycle.

**Methods in different authoring styles:**
- For *Composition API*: [/javascript/web-development/frontend/vue/vue-knowledge/using-composition-api/\_methods](/javascript/web-development/frontend/vue/vue-knowledge/using-composition-api/_methods.md)
- For *Options API*: [/javascript/web-development/frontend/vue/vue-knowledge/using-options-api/\_methods](/javascript/web-development/frontend/vue/vue-knowledge/using-options-api/_methods.md)

---
## Computed Properties:
They are functions that return a value based on other reactive data. They're defined in the computed section of a [SFC](/concepts-dev/sfc.md) and are accessed like regular data properties in the template. They are part of Vue's reactivity system and are available in every Vue component (SFC) by default.

- Better performance because they only are recalculated if their variables (dependencies too) are updated.
- Best for values that depend on reactive data and should cache results.

**Computed in different authoring styles:**
- For *Composition API*: [/javascript/web-development/frontend/vue/vue-knowledge/using-composition-api/\_computed](/javascript/web-development/frontend/vue/vue-knowledge/using-composition-api/_computed.md)
- For *Options API*: [/javascript/web-development/frontend/vue/vue-knowledge/using-options-api/\_computed](/javascript/web-development/frontend/vue/vue-knowledge/using-options-api/_computed.md)

---
