---
title: Free-tier vendors pause or delete idle resources
stage: operate
scope: domain:software
trigger: when relying on free-tier infrastructure in anything users touch
kind: heuristic
seen_in: 2
since: 2026-08
---

**Rule:** Assume a free-tier resource can be paused or deleted after inactivity while your environment variables still point at it. Know the vendor's idle policy, recognise its symptom, and have the recovery step written down.

**Why:**
- A free-tier Redis instance used for rate limiting was deleted after 14 days idle. DNS lookups failed and, without a fail-open wrapper, every write action broke.
- A hosted Postgres project on the free tier paused after about a week idle — twice. Every page that queried the database failed with a generic client-side error while the static landing page kept working, which made it look like a front-end bug.

**How to apply:**
1. For each free-tier dependency, write down: idle limit, what happens (pause vs delete), the symptom, the recovery step.
2. Quick probes: DNS for the resource host (empty means paused or deleted), the vendor's "tenant not found" error in server logs.
3. Wrap best-effort vendors so their absence degrades gracefully.
4. When resuming, confirm it is the right project (see confirming the target before you write).
5. Move anything critical off free tier before real users depend on it.
