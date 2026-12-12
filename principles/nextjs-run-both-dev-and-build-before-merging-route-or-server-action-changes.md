---
title: "Next.js: run both dev and build before merging route or server-action changes"
stage: verify
scope: tool:nextjs
trigger: before merging changes to routes or server-action files
kind: rule
seen_in: 2
since: 2026-06
---

**Rule:** Some Next.js errors surface only in one mode. Run both `next dev` and `next build` locally for route or server-action changes; CI that runs only build misses dev-only crashes.

**Why:**
- Two different dynamic segment names at the same path position (`api/x/[id]` next to `x/[token]/…`) crash `next dev` ("different slug names for the same dynamic path") but pass `next build`. It reached main with green CI and broke local development for weeks.
- A `'use server'` file may export only async functions. A non-async export was caught only by `next build`.

**How to apply:**
1. Route restructuring: start `next dev` and load the affected routes, and run `next build`.
2. Add a CI script that scans `app/` for conflicting dynamic segment names at one position.
3. Use one segment name per position, or split by a static segment first (`x/accept/[token]`, `x/revoke/[id]`).
4. Editing a `'use server'` file: run `next build` before pushing.
