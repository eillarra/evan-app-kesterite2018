# Agent guidance - Kesterite 2018 archive

Canonical source of truth for AI coding agents in this repo. `CLAUDE.md` and
`.github/copilot-instructions.md` symlink here.

## Core philosophy

- Challenge ambiguous, complex, or risky requests; suggest better alternatives.
- Maintainability first; KISS & YAGNI; consistency over novelty; self-documenting code,
  type hints everywhere, comments only for non-obvious _why_.

## Stack

- **Backend**: none. Content is fetched from the Evan API (`evan.ugent.be`) or from the
  committed archive snapshot in `public/data/`.
- **Frontend**: Vue 3 + Quasar CLI (Vite) SPA, TypeScript, Pinia. Builds to a static site
  (`dist/spa`).
- **Shared code**: `evan-kit` git submodule pinned at `2e85809`, consumed as a
  `file:./evan-kit` dependency; `@evan/*` import alias to `evan-kit/src`. Clone with
  `git clone --recurse-submodules` (or `git submodule update --init`). The Dockerfile
  re-clones the pinned checkout because Dokku does not send submodule contents.

## Commands

Node 24; yarn 4 via corepack. `yarn <script>` from `package.json` (`postinstall` runs
`quasar prepare`).

- `yarn dev` - live Evan API.
- `yarn archive` - refresh `public/data` from Evan.
- `yarn build:archived` - build the static archive.
- `yarn lint` / `yarn format`.

No unit-test runner in this repo; new logic worth testing belongs in the upstream
`evan-kit` repository, which has its own vitest suite.

## Commit conventions

Conventional Commits: `type(scope): description` - imperative, lowercase, no trailing
period, one line, no attribution trailers. Types: `feat` / `fix` / `docs` / `refactor` /
`test` / `chore` / `perf`. Breaking: `feat!:` / `BREAKING CHANGE:` footer. Never vague
(`wip`, `update`).

## TypeScript

- TS mandatory, no plain JS. No `any` without justification comment; `unknown` + type
  guards for untrusted input.
- `strict` in `tsconfig.json`; never relax flags to silence errors - fix the code.
- `interface` for extensible object shapes, `type` for unions / mapped types.
- ESLint flat config + Prettier; `yarn lint && yarn format` before commit.

## Vue

- Composition API; `<script setup lang="ts">` mandatory. No Options API.
- Pinia only for state. Quasar components + utility classes over native HTML / custom CSS.
- No API-calling logic in components - Pinia store or composable.
- Complex logic out of `<script setup>`: pure functions in `src/utils/`, stateful logic in
  composables.
- `MarkedDiv` takes `:text` (markdown), not `:content`.

## Content rules

- Content is managed in Evan, never hardcoded in pages.
- `public/data/` is a committed public snapshot; never add personal data or private files.
- Keep the old URL paths and trailing-slash redirects.
