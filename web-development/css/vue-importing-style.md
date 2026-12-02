#### Web development > Front-end > CSS
# On Vue: Importing styles

---
## Importing style globally:
In `/frontend/src/main.ts` (or `.js`):
```ts
// Importing:
//...

// CSS globals:
import "@/assets/styles/app.css";

// Declarations:
//...
```
==Avoid:== Don't call global styles directly in the `/frontend/index.html` because you lose some JS-driven tooling.

---
## Importing to a specific [SFC](/concepts-dev/sfc.md):
```html
<!-- Check if scoped or without scoped flag -->
<style lang="css" scoped>
@use '@/assets/styles/specific_style_file_for_a_sfc.css' as *;
</style>
```

---
