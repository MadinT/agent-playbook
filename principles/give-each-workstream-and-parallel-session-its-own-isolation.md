---
title: Give each workstream and parallel session its own isolation
stage: make
scope: domain:software
trigger: before the first commit of a workstream, and whenever another agent session may be working in the same codebase
kind: rule
seen_in: 2
since: 2026-05
---

**Rule:** Every workstream gets its own branch off the remote default branch, and every parallel session its own checkout; the default branch only receives merged PRs. Where separate checkouts are impossible, stage files by exact name and tell the owner about changes that are not yours.

**Why:**
- Several agent sessions worked in parallel on one repository (landing, schema rebuild, prototypes) and all committed to main. History interleaved: a schema commit landed between two landing commits, there was no clean PR boundary, and one workstream could not be reverted without the others.
- A mobile game: a parallel session worked in the same folder. A commit swept up its unfinished files, and device builds shipped with the other session's half-done work too — the leak went beyond version control. A separate worktree was not an option there: a vendor SDK lives only in the working copy, not in the repository, so a clean checkout does not build.

**How to apply:**
1. Branch before the first change: `git checkout -b <type>/<workstream> origin/main`.
2. Keep all commits for the workstream on it; merge as one coherent PR.
3. Parallel sessions: use a separate worktree each, inside the project (e.g. a gitignored `.worktrees/`), and confirm the toplevel and branch before every commit.
4. If a separate checkout cannot build (untracked SDKs, local assets): never `git add -A` or `git add .`; add files by exact name, read `git status` before every commit and build, and name any changes you did not make.
5. Add a pre-commit hook that blocks commits to the default branch; overrides need a stated reason.
