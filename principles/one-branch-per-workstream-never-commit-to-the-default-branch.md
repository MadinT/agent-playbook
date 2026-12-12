---
title: One branch per workstream; never commit to the default branch
stage: make
scope: tool:git
trigger: before the first commit of a workstream, especially with parallel agent sessions
kind: rule
seen_in: 1
since: 2026-05
---

**Rule:** Every workstream gets its own branch off the remote default branch; the default branch only receives merged PRs. Parallel sessions need separate checkouts.

**Why:** Several agent sessions worked in parallel on one repository (landing, schema rebuild, prototypes) and all committed to main. History interleaved: a schema commit landed between two landing commits, there was no clean PR boundary, and one workstream could not be reverted without the others.

**How to apply:**
1. Branch before the first change: `git checkout -b <type>/<workstream> origin/main`.
2. Keep all commits for the workstream on it; merge as one coherent PR.
3. Parallel sessions: use a separate worktree each, inside the project (e.g. a gitignored `.worktrees/`), and confirm the toplevel and branch before every commit.
4. Add a pre-commit hook that blocks commits to the default branch; overrides need a stated reason.

**Hypothesis (one level up):** parallel agents on one codebase each need their own isolation (domain:software).
