---
title: Surface structural decisions as options; wait for a pick
stage: decide
scope: universal
trigger: before building something that locks in a structural choice — schema, core type, component boundary, file split, how a screen behaves
kind: rule
seen_in: 3
since: 2026-04
---

**Rule:** Stop before the code. Present 2–3 options with trade-offs and a recommendation, then wait for the decision-owner to pick one.

**Why:**
- Software: a self-audit of a B2B SaaS app found that "prototype now, rewrite later" shortcuts on schema and layer boundaries compounded into weeks of rework. The owner asked for structural choices to be surfaced before code.
- Design: the agent built one variant of a home screen without asking; the owner rejected it (collapsible sections and a long feed). Behaviour of a screen is as structural for the user as a schema is for the code.
- Game design: the owner said "add a rating prompt"; the agent picked on its own where and when the player sees it and with which thresholds, and went straight to code. Where and when something appears to the user is a design decision: concept and 2–3 placement options first.

**How to apply:**
1. Name it: "this is a structural decision. Options A/B/C — which?"
2. For each option: what it costs now, what it costs to undo, what it rules out.
3. Recommend one, with the reason.
4. Routine fixes and styling: do them, no options needed.
5. Unsure whether it is structural? Ask once, briefly. Cheaper than undoing.
6. UI choices: show the options in a form the decider can judge (see the design principle on switchable prototypes).
