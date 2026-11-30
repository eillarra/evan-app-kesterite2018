<template>
  <q-layout v-if="_loaded" view="hHh lpR fff">
    <q-header class="bg-white text-dark kesterite__header">
      <div class="kesterite__content q-px-md">
        <div class="row items-center q-py-md kesterite__header-inner">
          <router-link
            :to="{ name: 'home' }"
            class="row items-center no-wrap q-gutter-sm text-inherit kesterite__brand"
          >
            <img src="/kesterite9.png" alt="9th European Kesterite Workshop" class="kesterite__logo" />
            <div>
              <div class="text-subtitle1 text-sm-h6 kesterite__title">{{ event?.full_name }}</div>
              <div class="text-caption kesterite__subtitle">{{ eventCaption }}</div>
            </div>
          </router-link>
          <q-space />
          <span class="kesterite__archive-badge gt-xs">Archived · 2018</span>
        </div>
      </div>

      <div class="kesterite__nav-bar">
        <div class="kesterite__content q-px-md">
          <q-tabs
            class="kesterite__tabs"
            active-color="primary"
            indicator-color="primary"
            align="left"
            no-caps
            dense
            :mobile-arrows="false"
          >
            <q-route-tab
              v-for="item in menu"
              :key="item.name"
              :to="{ name: item.name }"
              :exact="item.name === 'home'"
              :label="item.label"
              class="kesterite__tab"
            />
          </q-tabs>
        </div>
      </div>
    </q-header>

    <q-page-container>
      <q-page>
        <div class="kesterite__content q-px-md q-py-lg">
          <div class="kesterite__main">
            <router-view />
          </div>

          <footer class="kesterite__footer q-mt-lg">
            <div class="row items-center q-col-gutter-md q-py-md">
              <div class="col-12 col-md">
                <p class="text-caption q-mb-xs">&copy; 2018 <strong>Ghent University</strong></p>
                <p class="text-caption q-mb-xs">
                  Images reproduced with permission of
                  <a href="https://stad.gent/en" target="_blank" rel="noopener noreferrer">Stad Gent</a>.
                </p>
                <p class="text-caption q-mb-none">Financial support by FWO, Research Foundation Flanders.</p>
              </div>
              <div class="col-12 col-md-auto flex justify-end">
                <a href="https://www.fwo.be/en/" target="_blank" rel="noopener noreferrer">
                  <img src="/fwo.png" alt="FWO" class="kesterite__fwo" />
                </a>
              </div>
            </div>
          </footer>
        </div>
      </q-page>
    </q-page-container>
  </q-layout>
</template>

<script setup lang="ts">
import { computed, toRefs } from 'vue';

import { useEventStore } from '@evan/stores/event';
import { dateRange } from '@evan/utils/dates';

const eventStore = useEventStore();
const { _loaded, event } = toRefs(eventStore);

const eventCaption = computed<string>(() => {
  if (!event.value) return '';
  return `${event.value.city}, ${dateRange(event.value.start_date, event.value.end_date)}`;
});

const menu = [
  { name: 'home', label: 'Home' },
  { name: 'abstracts', label: 'Abstract submission' },
  { name: 'phdDay', label: 'PhD day' },
  { name: 'venue', label: 'Venue & Travel' },
  { name: 'schedule', label: 'Schedule' },
] as const;
</script>
