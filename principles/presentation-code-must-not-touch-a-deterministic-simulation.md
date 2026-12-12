---
title: Presentation code must not touch a deterministic simulation
stage: make
scope: domain:software
trigger: before changing visuals in a system whose logic runs on seeded randomness or fixed-step simulation
kind: rule
seen_in: 1
since: 2026-09
---

**Rule:** Anything done for looks lives in the presentation layer. It never reads from the simulation's random generator or changes positions the simulation owns.

**Why:** In a mobile game, a visual restyle broke balance gates repeatedly. Tests run from fixed seeds; one extra call to the random generator for a cosmetic effect shifted the whole sequence (dozens of failing tests), and moving slots to fit the art dropped two balance gates.

**How to apply:**
1. Keep the simulation's state and random generator private to it; the view reads, never writes.
2. Offset sprites and anchors at draw time, not in the model.
3. Cosmetic randomness gets its own generator.
4. After a visual change, the seeded test suite must be unchanged.
