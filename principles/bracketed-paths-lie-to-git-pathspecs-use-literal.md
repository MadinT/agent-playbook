---
title: Bracketed paths lie to git pathspecs — use :(literal)
stage: verify
scope: tool:git
trigger: when a git command on a path containing [ ] returns nothing
kind: rule
seen_in: 1
since: 2026-06
---

**Rule:** Git treats `[id]`, `[slug]` and similar path segments as glob character classes. `git log`, `git ls-files` and `git grep` on such paths silently return empty. Use the `:(literal)` pathspec.

**Why:** Time was wasted chasing "no history" for files in dynamic-route folders that had plenty of history.

**How to apply:**
1. `git log -- ':(literal)app/api/items/[id]/route.ts'`
2. Or list the directory: `git ls-tree -r <ref> -- app/api/items/`
3. Treat empty output on a bracketed path as suspicious, not as an answer.
