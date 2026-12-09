<script setup lang="ts">
import { useSeoMeta } from "@unhead/vue";
// ...
// Components:
// Reserved space...

// Declarations > Props:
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

// Mounting & Watching:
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
  <!-- TermsView - START -->
  <h1>TERMS OF USE</h1>
  <!-- TermsView - END -->
</template>

<style lang="scss" scoped></style>
