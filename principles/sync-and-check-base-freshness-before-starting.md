---
title: Sync and check base freshness before starting
stage: frame
scope: tool:git
trigger: at the start of any session in a repository
kind: checklist
seen_in: 1
since: 2026-06
---

**Rule:** Fetch first, then check how far your branch is from the remote default branch. Start new work from the remote default branch, not a local copy.

**Why:** Half a day went into re-implementing work that had already been merged: the local base was several PRs behind, and file timestamps and copies looked plausible, so nobody fetched first.

**How to apply:**
1. `git fetch origin`
2. `git log --oneline -1 origin/main` and `git rev-list --left-right --count HEAD...origin/main`
3. New workstream: `git checkout -b <branch> origin/main`.
4. If behind, rebase or restart before writing code.

**Hypothesis (one level up):** start from the current state, not an earlier snapshot. Also seen in design: a prototype built on an older prototype instead of production.
