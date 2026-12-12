---
title: A schema change ships as a unit
stage: ship
scope: tool:postgres
trigger: when a PR changes the database schema
kind: checklist
seen_in: 2
since: 2026-05
---

**Rule:** The schema change, its migration file and its application to production travel together, in dependency order: migration file committed in the same PR, migration applied and verified on the right database before (or immediately as) the code that needs it deploys.

**Why:**
- Code before schema: the hosting platform did not run migrations on deploy. A merged PR selected a column that did not exist in production, and every workspace page crashed. Two unrelated fix PRs were suspected first, until server logs showed the real error. Later, a migration was applied to the wrong database and a production form failed.
- Schema without file: a column was added by hand-run SQL, but the generated migration file was never committed. The CI drift check failed on every later push until a separate cleanup PR.

**How to apply:**
1. After generating a migration, commit the SQL and its metadata in the same commit as the schema change.
2. Write hand-run SQL idempotently (`IF NOT EXISTS`).
3. Before merging code that needs the migration: name the target database, apply, then run a read-only check (e.g. `information_schema.columns`) and get its result. "Applied" is not proof.
4. After policy or role changes, run a write-path probe under the application role inside a rolled-back transaction.
5. Prefer a CI job that compares the production schema with the migrations and stays red until they match.

**Hypothesis (one level up):** deploy dependencies before dependents and verify each layer (domain:software).
