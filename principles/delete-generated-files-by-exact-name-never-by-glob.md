---
title: Delete generated files by exact name, never by glob
stage: make
scope: domain:software
trigger: when deleting generated files that sit next to hand-written or earlier generated ones
kind: rule
seen_in: 1
since: 2026-11
---

**Rule:** Remove a generated file by its exact name. A glob that matches the new file can also match an existing one with the same prefix.

**Why:** After generating a migration, `rm migrations/00NN_*.sql` removed the new file and an existing, hand-written migration with the same number. It had to be restored from git.

**How to apply:**
1. Copy the exact filename from the generator's output.
2. If you must use a pattern, list its matches first (`ls <pattern>`) and check the count.
3. Prefer `git clean -n` / `git status` to see what is untracked before deleting.
