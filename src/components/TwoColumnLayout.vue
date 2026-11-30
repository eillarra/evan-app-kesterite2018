<template>
  <div class="row q-col-gutter-md items-stretch kesterite__columns q-mt-md">
    <div class="col-12 col-md-8 kesterite__column-main">
      <slot />
    </div>
    <div class="col-12 col-md-4 kesterite__column-side">
      <slot name="side" />
    </div>
  </div>
</template>

<script setup lang="ts">
defineOptions({ name: 'TwoColumnLayout' });
</script>
