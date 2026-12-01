<script setup lang="ts">
import { useSeoMeta } from "@unhead/vue";
// Components:
// Reserved space...

// Custom HTML <head>:
const viewTitle = "Resetting Password";
//const viewDesc = "xxxxxxxxxxxxxxxxxxxxxx";
useSeoMeta({
    // Commonly used by browser tab and history, Google services:
    title: viewTitle,
    //description: viewDesc,
    // Friendly for other services like Discord, LinkedIn, Facebook, X, WhatsApp:
    ogTitle: viewTitle,
    //ogDescription: viewDesc,
});
</script>

<template>
    <!-- ResettingPwd - START -->
    <h1>{{ viewTitle }}</h1>
    <!-- ResettingPwd - END -->
</template>
