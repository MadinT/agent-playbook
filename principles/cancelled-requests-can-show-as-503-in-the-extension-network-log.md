---
title: Cancelled requests can show as 503 in the extension network log
stage: verify
scope: tool:chrome
trigger: when a 503 appears only in a browser-extension network log
kind: heuristic
seen_in: 1
since: 2026-09
---

**Rule:** A browser-automation extension's network log can report a cancelled request as status 503. Confirm on the server before treating it as an incident.

**Why:** "503s" on a publish POST and on framework prefetches looked like server failures. An abort-controller probe reproduced the 503 from a cancelled request; the server had no errors, and sequential and parallel requests all returned 200.

**How to apply:**
1. Check server logs and the response headers for real platform errors.
2. Reproduce the request directly (curl, or fetch in the page) and compare.
3. If the 503 appears only for requests the page cancelled (navigation, prefetch), it is the log, not the server.
