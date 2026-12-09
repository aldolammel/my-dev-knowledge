<script setup lang="ts">
import { useHead } from "@unhead/vue";
// Components:
import NewsletterFormCommon from "@/components/common/NewsletterFormCommon.vue";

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
const viewTitle = "Home";
const viewDesc = "Welcome to our webpage.";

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
  <h1>HOME PUBLIC</h1>
  <NewsletterFormCommon />
</template>

<style lang="scss" scoped></style>
