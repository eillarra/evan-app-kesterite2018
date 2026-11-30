<template>
  <div>
    <h2 class="kesterite__page-title">Abstract submission</h2>

    <TwoColumnLayout>
      <marked-div v-if="closed" :text="closed.value" class="kesterite__prose text-body1" />

      <template #side>
        <h3 class="kesterite__side-title">Deadline</h3>
        <p class="text-body2 q-mb-sm">Abstract submission closed on <strong>7 September 2018</strong>.</p>
        <p class="text-caption text-grey-7 q-mb-none">The workshop took place on 29-30 November 2018.</p>
      </template>
    </TwoColumnLayout>
  </div>
</template>

<script setup lang="ts">
import { computed, toRefs } from 'vue';
import { useMeta } from 'quasar';

import { useEventStore } from '@evan/stores/event';

import TwoColumnLayout from '@/components/TwoColumnLayout.vue';

const eventStore = useEventStore();
const { contentsDict } = toRefs(eventStore);

const closed = computed(() => contentsDict.value['submissions_closed']);

useMeta({ title: 'Abstract submission' });
</script>
