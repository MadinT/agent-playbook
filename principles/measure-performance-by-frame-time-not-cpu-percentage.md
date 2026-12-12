---
title: Measure performance by frame time, not CPU percentage
stage: verify
scope: domain:software
trigger: before judging a performance change on a phone
kind: anti-pattern
seen_in: 1
since: 2026-08
---

**Rule:** CPU percentage is a misleading proxy on phones. Measure frame time, and above all the worst frames.

**Why:** In a mobile game CPU% gave the wrong diagnosis twice: the phone heats up and throttles, and when a fix worked (twice as many frames) CPU load went up, so the working fix was reverted. Separately, the engine's mobile default caps the frame rate, which hides gains unless you know the cap.

**How to apply:**
1. Instrument frame time; report average and worst frames (e.g. 99th percentile).
2. Measure on a cooled-down phone, same scene, same duration.
3. Change one thing per measurement.
4. Know the frame-rate cap in effect before interpreting numbers.

**Hypothesis (one level up):** measure the outcome users feel, not a proxy that moves for other reasons.
