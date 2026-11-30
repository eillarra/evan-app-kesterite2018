<template>
  <div>
    <marked-div v-if="event" :text="event.presentation" class="kesterite__prose text-body1" />

    <q-separator class="q-my-lg" />

    <TwoColumnLayout>
      <marked-div v-if="committees" :text="committees.value" class="kesterite__prose text-body2" />

      <template #side>
        <h3 v-if="logosContent" class="kesterite__side-title">{{ logosContent.value }}</h3>
        <div class="row q-col-gutter-md items-center">
          <div v-for="logo in logos" :key="logo.id" class="col-6 text-center">
            <img :src="logo.file" :alt="logo.description" :title="logo.description" class="kesterite__sponsor-logo" />
          </div>
        </div>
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
import { contentFiles } from '@/utils/content';

const eventStore = useEventStore();
const { event, contentsDict } = toRefs(eventStore);

const committees = computed(() => contentsDict.value['home_committees']);
const logosContent = computed(() => contentsDict.value['home_logos'] as ContentWithFiles | undefined);
const logos = computed(() => contentFiles(logosContent.value));

useMeta({ title: 'Home' });
</script>
