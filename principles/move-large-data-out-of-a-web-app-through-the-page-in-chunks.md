---
title: Move large data out of a web app through the page, in chunks
stage: operate
scope: tool:chrome
trigger: when pulling query results or sheet data out of a web console via browser automation
kind: heuristic
seen_in: 2
since: 2026-09
---

**Rule:** Do not rely on reading a big result off the rendered page. Pack it in chunks inside the page and move it out through a channel the automation can read reliably.

**Why:**
- A cloud query console truncated results at roughly 100 KB. What worked: aggregate rows into one cell in chunks and copy each out via the clipboard. Waiting on timers inside page JavaScript froze the tab; taking a snapshot before reading kept things responsive.
- A spreadsheet: fetch the CSV export from inside the page, store it in localStorage, then output it via `textContent` on a plain page — Trusted Types blocked `innerHTML`.

**How to apply:**
1. Check the console's output limit first; size chunks below it.
2. Prefer the app's own export endpoint, fetched from the page's context (it carries the session).
3. Move data out via clipboard, localStorage or a plain page using `textContent`; avoid `innerHTML` under Trusted Types.
4. Do not block inside page JavaScript waiting for timers; poll from the automation side.
5. Verify the row count after transfer.
