---
title: Mockup, approval, then logic for new surfaces
stage: plan
scope: domain:design
trigger: when planning a new surface with high visual-fidelity requirements
kind: heuristic
seen_in: 2
since: 2026-05
---

**Rule:** Split a new surface into two steps: a static mockup with hardcoded data, reviewed and approved where it will live; then the data wiring, with no visual changes.

**Why:**
- A phase shipped that matched the written spec but not the prototype: three separate routes instead of one unified canvas. Tests and spec reviews checked "did we build what the spec said", not "does this match the prototype", and the spec itself was wrong.
- A mobile game: animated scenes in cards were approved as browser mockups before any code. For art, a vertical slice on a free trial came before ordering dozens of images.

**How to apply:**
1. First PR: static mockup at the real route, hardcoded data, an obvious "static mockup" badge, auth kept.
2. Wait for explicit visual approval on the deployed page.
3. Second PR: wire real data; no visual changes.
4. Small cosmetic changes to existing surfaces can go in one PR.
5. If preview deployments do not work, the review happens on production: keep the change easy to revert.

**Hypothesis (one level up):** validate intent with a cheap artifact before expensive wiring.
