---
title: "Mobile-only bug: rule out a race before layout"
stage: verify
scope: domain:software
trigger: when a bug is reported "only on the phone"
kind: heuristic
seen_in: 2
since: 2026-09
---

**Rule:** "Doesn't work on mobile" may be timing, not width. Mobile round-trips take seconds instead of ~150 ms and widen race windows you never hit on desktop.

**Why:**
- Setting a score on a phone did not stick. Half a day could have gone into tap targets and media queries. The cause: an inline editor sent an optimistic-concurrency token that was refreshed only after the previous save refetched. Any tap inside that window went out with a stale token, the server answered "conflict", and the client discarded the input. On desktop the window was ~150 ms; on mobile networks every tap after the first lost.
- A mobile game: "buttons don't respond", only on one phone, was a deadlock between two threads while an SDK initialised. The false trails were the obvious differences: graphics API, vendor skin, screen refresh rate.

**How to apply:**
1. Ask what exactly is seen: "nothing happens" points to input; "applies, then reverts" points to network or a race.
2. Reproduce a race on desktop by forcing the window: two actions 300–600 ms apart, or throttled network — not by narrowing the browser.
3. Still check the width, but it answers a different question.
4. Find every place that uses the same concurrency-token pattern; if the token does not come from the previous save's response, the same race is there.

**Hypothesis (one level up):** an environment-specific symptom may be timing, not the obvious difference.
