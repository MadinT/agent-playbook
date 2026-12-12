---
title: Test a difficulty curve against several user models
stage: verify
scope: domain:product
trigger: when tuning difficulty, pacing or friction for a broad audience
kind: heuristic
seen_in: 1
since: 2026-10
---

**Rule:** One "competent" simulated user is not the audience. Measure against several user models — casual, experienced, impatient, one who over-relies on a single tactic — and set the target for the weakest one you serve.

**Why:** A mobile game aimed at a mass audience was tuned against one sensible bot. The owner: "the curve must be democratic." With six player models, a change that helped strong players dropped the casual model to zero wins, and was rejected on that measurement.

**How to apply:**
1. Define the user models and a target per model (e.g. the casual model completes most levels without long losing streaks; strong players still meet a challenge peak).
2. Run every tuning change against all models, not only the overall gate.
3. Reject changes that help strong models at the expense of the weakest target.
