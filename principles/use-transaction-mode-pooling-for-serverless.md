---
title: Use transaction-mode pooling for serverless
stage: operate
scope: tool:postgres
trigger: when choosing a database connection string for serverless functions
kind: rule
seen_in: 1
since: 2026-09
---

**Rule:** Serverless functions connect through a transaction-mode pooler, not session mode. Many short-lived instances, each with its own small pool, exhaust session-mode slots.

**Why:** Production intermittently showed a blank error screen. The connection string went through a session-mode pooler capped at 15 backends; an app pool of 5 connections times several serverless instances used up the slots, and idle timeouts made it come and go. The code was already compatible with transaction mode (no prepared statements, per-transaction `SET LOCAL`); switching the port fixed it.

**How to apply:**
1. Use the pooler's transaction-mode endpoint for serverless.
2. Disable prepared statements in the driver; scope session settings with `SET LOCAL` inside transactions.
3. Watch for "max clients / session" errors as the symptom.
4. Check every environment's connection string, not only local.
