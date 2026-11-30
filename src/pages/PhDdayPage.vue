<template>
  <div>
    <h2 class="kesterite__page-title">PhD day</h2>

    <q-banner class="kesterite__banner q-mt-md q-mb-lg" rounded>
      The PhD day took place on 28 November 2018 at EnergyVille. Registration is closed.
    </q-banner>

    <TwoColumnLayout>
      <marked-div v-if="program" :text="program.value" class="kesterite__prose text-body1" />

      <template #side>
        <img v-if="programImage" :src="programImage.file" alt="PhD day" class="kesterite__photo q-mb-md" />
        <h3 class="kesterite__side-title">Location</h3>
        <p class="text-body2 q-mb-none">
          EnergyVille, Genk<br />
          28 November 2018
        </p>
      </template>
    </TwoColumnLayout>
  </div>
</template>

<script setup lang="ts">
import { computed, toRefs } from 'vue';
import { useMeta } from 'quasar';

import { useEventStore } from '@evan/stores/event';

import TwoColumnLayout from '@/components/TwoColumnLayout.vue';
import type { ContentWithFiles } from '@/types/kesterite';
import { firstContentFile } from '@/utils/content';

const eventStore = useEventStore();
const { contentsDict } = toRefs(eventStore);

const program = computed(() => contentsDict.value['program'] as ContentWithFiles | undefined);
const programImage = computed(() => firstContentFile(program.value));

useMeta({ title: 'PhD day' });
</script>
