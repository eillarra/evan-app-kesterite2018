<template>
  <div>
    <h2 class="kesterite__page-title">Venue &amp; Travel</h2>

    <TwoColumnLayout>
      <h3 class="kesterite__section-title">Venue</h3>
      <p class="kesterite__venue-name">Culture and Convention Center Het Pand</p>

      <marked-div v-if="presentation" :text="presentation.value" class="kesterite__prose text-body1" />
      <img
        v-if="presentationImage"
        :src="presentationImage.file"
        alt="Het Pand"
        class="kesterite__photo q-mt-md q-mb-lg"
      />

      <h3 class="kesterite__section-title">Accommodation</h3>
      <marked-div v-if="accommodation" :text="accommodation.value" class="kesterite__prose text-body2" />

      <div class="row q-col-gutter-sm q-mt-md">
        <div class="col-12 col-sm-auto">
          <q-btn
            color="primary"
            no-caps
            href="https://drive.google.com/open?id=1IpAJZgSkPZ74BiluZS6Op07WVebE80lh&amp;usp=sharing"
            target="_blank"
            rel="noopener noreferrer"
            class="full-width"
          >
            <IconMap class="kesterite__button-icon" />
            <span>View map with hotels</span>
          </q-btn>
        </div>
        <div class="col-12 col-sm-auto">
          <q-btn
            color="primary"
            outline
            no-caps
            href="https://visit.gent.be/en/how-get-ghent"
            target="_blank"
            rel="noopener noreferrer"
            class="full-width"
          >
            <IconMap class="kesterite__button-icon" />
            <span>More information at stad.gent</span>
          </q-btn>
        </div>
      </div>

      <template #side>
        <h3 class="kesterite__section-title">Transportation</h3>
        <marked-div v-if="transportation" :text="transportation.value" class="kesterite__prose text-body2" />
      </template>
    </TwoColumnLayout>
  </div>
</template>

<script setup lang="ts">
import { computed, toRefs } from 'vue';
import { useMeta } from 'quasar';

import { useEventStore } from '@evan/stores/event';

import TwoColumnLayout from '@/components/TwoColumnLayout.vue';
import IconMap from '@/components/icons/IconMap.vue';
import type { ContentWithFiles } from '@/types/kesterite';
import { firstContentFile } from '@/utils/content';

const eventStore = useEventStore();
const { contentsDict } = toRefs(eventStore);

const presentation = computed(() => contentsDict.value['venue_presentation'] as ContentWithFiles | undefined);
const presentationImage = computed(() => firstContentFile(presentation.value));
const accommodation = computed(() => contentsDict.value['venue_accommodation']);
const transportation = computed(() => contentsDict.value['venue_transportation']);

useMeta({ title: 'Venue & Travel' });
</script>
