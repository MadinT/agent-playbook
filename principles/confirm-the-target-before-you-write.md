---
title: Confirm the target before you write
stage: operate
scope: domain:software
trigger: before any write command or change against a repo, branch, database or cloud project — yours, or one you ask a human to run
kind: checklist
seen_in: 2
since: 2026-08
---

**Rule:** Before a write, confirm exactly which repo, branch, database or project it will hit, by an identifier you read from the target itself. A check run against the same wrong target will agree with the write.

**Why:**
- git: a stray nested repository inside a subdirectory survived a cleanup. A session that changed into that directory committed into the inner repo; history and remote looked plausible but were a stale snapshot. Later, from inside a worktree that lived in the main checkout, `cd ..` landed in the main repo and `git add -A && git commit` committed the owner's untracked private files to the wrong branch (caught before push).
- Postgres: three times a migration or diagnostic ran in the wrong hosted database project — an empty leftover project in another region. Both the migration and its verification queries "succeeded" and agreed with each other, because both ran against the same wrong database; diagnosis chased caches for an hour. Once, an hour went into resuming the wrong paused project. Most recently a migration was applied to the wrong database because the agent never named the target.

**How to apply:**
1. git: run `git rev-parse --show-toplevel` and `git branch --show-current` before committing; use absolute `cd` paths in worktrees; never `cd ..` before `git add -A`.
2. If `git rev-parse --show-toplevel` prints a subdirectory, a nested repo exists: remove it before any git command.
3. Databases: compare the project identifier in the console URL with the one in the deployed connection string before running SQL.
4. When a human runs it: name the exact target (project name and identifier) in the instruction, and give a read-only query whose result proves the change landed there.
5. Delete leftover projects and repos that can be confused with the real one.

**Hypothesis (one level up):** before an irreversible action, confirm exactly what it will hit; a check run against the same wrong target agrees with it.
