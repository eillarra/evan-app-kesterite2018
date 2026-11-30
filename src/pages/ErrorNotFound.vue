<template>
  <div class="text-center q-pa-xl">
    <h1 class="text-h3 text-primary q-mb-md">404</h1>
    <p class="text-h6 q-mb-lg">Page not found.</p>
    <q-btn color="primary" label="Back to home" :to="{ name: 'home' }" />
  </div>
</template>

<script setup lang="ts">
import { useMeta } from 'quasar';

useMeta({ title: 'Page not found' });
</script>
