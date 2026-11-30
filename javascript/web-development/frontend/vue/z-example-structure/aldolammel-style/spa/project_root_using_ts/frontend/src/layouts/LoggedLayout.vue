<script setup lang="ts">
import MainMenu from "@/components/navigation/MainMenu.vue";
import FooterMenu from "@/components/navigation/FooterMenu.vue";
</script>

<template>
    <MainMenu />

    <!-- /views/logged/*.vue load here: -->
    <RouterView />

    <FooterMenu />
</template>

<style lang="scss" scoped></style>
