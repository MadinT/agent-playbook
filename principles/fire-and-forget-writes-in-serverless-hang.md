---
title: Fire-and-forget writes in serverless hang
stage: make
scope: domain:software
trigger: when adding a non-awaited database write inside a serverless function
kind: anti-pattern
seen_in: 1
since: 2026-10
---

**Rule:** Do not leave a write un-awaited in a serverless handler. The platform may freeze the function after the response, and the half-done write keeps its lock. Use the platform's post-response hook, set lock and statement timeouts, and throttle.

**Why:** A "last used at" timestamp on API tokens was updated fire-and-forget. In serverless the update hung for 11 minutes and held a lock on the tokens table, blocking a migration. Fixed with a post-response hook (`after()`-style), lock and statement timeouts, and at most one update per minute per token.

**How to apply:**
1. Await the write, or schedule it with the platform's post-response API.
2. Set `lock_timeout` and `statement_timeout` on best-effort writes.
3. Throttle bookkeeping writes (e.g. once per minute per row).
4. Treat a long-held lock on a hot table as a symptom to check for orphaned writes.
