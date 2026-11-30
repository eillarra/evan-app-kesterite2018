# Kesterite 2018 archive

Static archive of the 9th European Kesterite Workshop (Ghent, 29-30 November 2018). The
site replaces the retired dynamic Django site at `kesterite2018.ugent.be`.

## Content

All content lives in Evan as the hidden event `kesterite2018`:

- event presentation, dates and city from the Evan event;
- content blocks `home_committees`, `home_logos`, `venue_presentation`,
  `venue_accommodation`, `venue_transportation`, `submissions_open`,
  `submissions_closed`, `program`, `schedule` and `phd_day_registration`;
- public files attached to those blocks (sponsor logos, venue and programme photos, the
  abstract template and the programme PDF).

The public snapshot in `public/data/` is committed so the archive can be rebuilt without
the Evan API. To refresh it after a content change:

```bash
yarn archive
```

This runs `evan-kit`'s archive script against `https://evan.ugent.be/api/v1/` and
rewrites the file URLs to `/data/media/...`.

## Development

```bash
corepack enable
yarn
yarn dev
```

Without `ARCHIVED`, the app fetches the live Evan API. To develop against the committed
snapshot, build with `ARCHIVED=true`.

## Build

```bash
yarn build:archived   # static SPA in dist/spa, served from public/data
```

`yarn build` builds the live-API version.

## Routes

The old URLs are preserved:

- `/`
- `/venue/`
- `/abstracts/`
- `/phd-day/`
- `/phd-day/registration/` redirects to `/phd-day/`
- `/schedule/`

## Deploy

The included `Dockerfile` builds the archived SPA and serves it with nginx, including the
history-mode fallback and the cache headers in `deploy/nginx.conf`.

`evan-kit` is a pinned submodule (`2e85809`). Dokku does not send submodule contents, so
the Dockerfile clones that exact checkout before `yarn install`.

## Privacy

Only public workshop content is imported and archived. The legacy abstracts, PhD-day
registrations, users and private PDFs are not part of this repository.
