---
title: Describe plans as user scenarios
stage: communicate
scope: domain:product
trigger: when describing a multi-step plan, phase or roadmap
kind: heuristic
seen_in: 1
since: 2026-05
---

**Rule:** Describe each step by what changes for the user: "after X ships, the user can …; still can't …". Implementation details go below, as a secondary block.

**Why:** A phase plan described through tables, server actions and components was sent back: "describe the phases through user scenarios — what exactly will I be able to do after each?" After the rewrite, the owner asked for every change to be described this way.

**How to apply:**
1. For each milestone: "After X: user can …; still can't …".
2. Put schema, components and endpoints in a technical section below.
3. Applies to ports, performance work and refactors too.
4. Skip for single-commit changes where the user impact is obvious.
