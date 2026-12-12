---
title: Name the cause before offering a workaround
stage: decide
scope: domain:design
trigger: when something looks wrong and hiding it (cover, overlay, override) is tempting
kind: anti-pattern
seen_in: 1
since: 2026-09
---

**Rule:** Find out why it looks wrong before proposing to hide it. Fix the cause; if you still offer a cover-up, label it as a workaround.

**Why:** Floor seams in a mobile game showed through a menu. The agent proposed covering the menu with an opaque background; the cause was the art itself (an uneven tile step and a hard seam). The owner: "don't look for crutch solutions."

**How to apply:**
1. Before proposing a fix, state the cause in one sentence.
2. If you cannot name it, investigate first (zoom to 1:1, isolate the layer).
3. A cover, overlay or override is offered only labelled "workaround", next to the real fix and its cost.

**Hypothesis (one level up):** fix the cause, not the symptom; label any workaround as a workaround.
