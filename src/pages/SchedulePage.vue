<template>
  <div>
    <h2 class="kesterite__page-title">Schedule</h2>

    <TwoColumnLayout>
      <marked-div v-if="schedule" :text="schedule.value" class="kesterite__prose text-body1" />

      <template #side>
        <h3 class="kesterite__side-title">Programme</h3>
        <p class="text-body2">Download the full workshop programme as a PDF.</p>
        <q-btn
          v-if="programmeFile"
          color="primary"
          no-caps
          :href="programmeFile.file"
          target="_blank"
          rel="noopener noreferrer"
        >
          <IconDownload class="kesterite__button-icon" />
          <span>Download PDF</span>
        </q-btn>
      </template>
    </TwoColumnLayout>
  </div>
</template>

<script setup lang="ts">
import { computed, toRefs } from 'vue';
import { useMeta } from 'quasar';

import { useEventStore } from '@evan/stores/event';

import TwoColumnLayout from '@/components/TwoColumnLayout.vue';
import IconDownload from '@/components/icons/IconDownload.vue';
import type { ContentWithFiles } from '@/types/kesterite';
import { firstContentFile } from '@/utils/content';

const eventStore = useEventStore();
const { contentsDict } = toRefs(eventStore);

const schedule = computed(() => contentsDict.value['schedule'] as ContentWithFiles | undefined);
const programmeFile = computed(() => firstContentFile(schedule.value));

useMeta({ title: 'Schedule' });
</script>
