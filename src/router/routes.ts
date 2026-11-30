import type { RouteRecordRaw } from 'vue-router';

const routes: RouteRecordRaw[] = [
  {
    path: '/',
    component: () => import('layouts/MainLayout.vue'),
    children: [
      {
        path: '',
        name: 'home',
        component: () => import('pages/IndexPage.vue'),
      },
      {
        path: '/venue/',
        name: 'venue',
        component: () => import('pages/VenuePage.vue'),
      },
      {
        path: '/abstracts/',
        name: 'abstracts',
        component: () => import('pages/AbstractsPage.vue'),
      },
      {
        path: '/phd-day/',
        name: 'phdDay',
        component: () => import('pages/PhDdayPage.vue'),
      },
      {
        path: '/phd-day/registration/',
        redirect: { name: 'phdDay' },
      },
      {
        path: '/schedule/',
        name: 'schedule',
        component: () => import('pages/SchedulePage.vue'),
      },
    ],
  },

  {
    path: '/:catchAll(.*)*',
    component: () => import('pages/ErrorNotFound.vue'),
  },
];

export default routes;
