---
title: Fail open on best-effort infrastructure
stage: make
scope: domain:software
trigger: when calling non-critical infrastructure (rate limiting, analytics, presence) inside a critical path
kind: rule
seen_in: 1
since: 2026-08
---

**Rule:** Wrap best-effort calls so that their failure degrades to the safe fallback instead of breaking the action they guard. "Configured but down" is a different failure mode from "not configured".

**Why:** A rate limiter had a fallback for missing credentials but not for a failing network call. The free-tier vendor deleted the idle instance while the environment still pointed at it. A DNS error propagated through the rate-limit wrapper and broke every write action in the app. The browser showed only a redacted generic error; the cause surfaced only in server logs.

**How to apply:**
1. For any call that is (a) not the primary data path and (b) has a safe degraded behaviour (skip, in-memory fallback, no-op): try/catch and fall back.
2. Log the failure so it is visible.
3. Test it: mock the vendor SDK to reject and assert the wrapper resolves.
4. Audit the other best-effort calls for the same gap.

**Hypothesis (one level up):** a safeguard must not become a single point of failure for what it guards.
