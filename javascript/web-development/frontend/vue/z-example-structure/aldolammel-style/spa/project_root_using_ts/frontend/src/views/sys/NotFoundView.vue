<script setup lang="ts">
import { useSeoMeta } from "@unhead/vue";
// ...
// Components:
// Reserved space...

// Declarations > Refs:
// Reserved space...

// Declarations > Reactive:
// Reserved space...

// Declarations > Stores:
// Reserved space...

// Declarations > computed:
// Reserved space...

// Declarations > Others:
const viewTitle = "XXXXXXX";
const viewDesc = "Xxxxxxxxxxxxxxxxxxxxxxxxxxxx.";

// Methods:
// Reserved space...

// Mounting:
// Reserved space...

// Custom HTML <head>:
useSeoMeta({
    // Commonly used by browser tab and history, Google services:
    title: viewTitle,
    description: viewDesc,
    // Friendly for other services like Discord, LinkedIn, Facebook, X, WhatsApp:
    ogTitle: viewTitle,
    ogDescription: viewDesc,
});
</script>

<template>
  <!-- NotFoundView - START -->
  <h1>NOT FOUND 404</h1>
  <!-- NotFoundView - END -->
</template>

<style lang="scss" scoped></style>
