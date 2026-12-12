---
title: Clean up branches and stashes after merge
stage: ship
scope: tool:git
trigger: after a PR merges
kind: checklist
seen_in: 1
since: 2026-06
---

**Rule:** Delete the merged branch locally and remotely right away; stashes live minutes, not weeks.

**Why:** About 60 stale local branches, as many remote ones and 18 orphan stashes accumulated and took a half-day cleanup session.

**How to apply:**
1. Merge with branch deletion (`gh pr merge --delete-branch`), unless it is the base of a stacked PR (retarget the child first).
2. Squash merges do not show in `git branch --merged`; confirm via `gh pr list --state merged` (head ref → PR) before bulk deletion.
3. Anything worth keeping goes on a branch, not in a stash.
4. Before `git stash clear`, save each stash as a patch: `git stash show -p --include-untracked stash@{i} > file.patch`.
