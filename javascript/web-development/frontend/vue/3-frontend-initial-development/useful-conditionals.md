#### JavaScript > Front-end > Vue > Initial development
# Useful conditionals

---
## Removing a component based on the current route:
For SPA:
```html
<script setup lang="ts">
import { computed } from "vue";
import { useRoute } from "vue-router";
// Components:
import SupportMenu from "@/components/navigation/SupportMenu.vue";
// Declarations:
const route = useRoute();
const showSupportMenu = computed(() => route.name !== "HomePublic");  // if user is NOT in home, show the support menu!
</script>

<template>
	<!-- ... -->
	<ScreenBaseSimplerPublicMenu v-if="showSupportMenu" />
	<!-- ... -->
</template>
```

---
