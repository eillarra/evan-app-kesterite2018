<template>
  <router-view />
</template>

<script setup lang="ts">
import { Loading, useMeta } from 'quasar';
import { watchEffect } from 'vue';

import { useEventStore } from '@evan/stores/event';
import { setupDates } from '@evan/utils/dates';

import { EVAN_EVENT_CODE, EVAN_EVENT_IS_VIRTUAL, EVAN_EVENT_TIMEZONE } from '@/constants';

setupDates(EVAN_EVENT_TIMEZONE, EVAN_EVENT_IS_VIRTUAL);

Loading.show({ delay: 0 });

const eventStore = useEventStore();

// Static archive build: serve event data from /data/ instead of the Evan API.
if (process.env.ARCHIVED) {
  eventStore.setArchived(true);
}

eventStore.init(EVAN_EVENT_CODE).catch(() => {
  Loading.hide();
});

watchEffect(() => {
  if (eventStore._loaded) {
    Loading.hide();
  }
});

useMeta({
  title: 'Kesterite 2018',
  titleTemplate: (title) => (title === 'Kesterite 2018' ? title : `${title} - Kesterite 2018`),
});
</script>
