---
title: Verify what you copy
stage: make
scope: universal
trigger: before reusing an existing pattern, snippet or phrase as the base for new work
kind: rule
seen_in: 2
since: 2026-09
---

**Rule:** "It already exists here" is not evidence that it works. Check the pattern or phrase on its own before you copy it; if it is broken, fix the source, do not add a copy.

**Why:**
- Code: to make a title field auto-grow, the agent copied the auto-grow effect "from the description field next to it". On production neither field grew: the effect never fired on mount because the drawer body arrived later through a portal. The description had been broken since day one. It took a second PR. Earlier, four copies of a form-field helper drifted: a grid fix landed in one copy and the others broke the mobile layout.
- Writing: a sentence on a pitch-deck cover was grammatically broken. It had been copied verbatim from the product spec, where it was already broken.

**How to apply:**
1. Code: measure the pattern live (DOM, logs, a run), not "the code looks right".
2. If the source is broken, fix the mechanism for every place at once.
3. Text: re-read a borrowed phrase as a standalone sentence; rewrite in your own words and check the meaning.
4. If the canonical source itself is wrong, tell its owner instead of silently fixing your copy.
