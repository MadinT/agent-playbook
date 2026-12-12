---
title: One source of truth for things that must agree
stage: make
scope: domain:software
trigger: when a bug reads "works here, broken there", or before adding a second copy of a list, formula or config
kind: rule
seen_in: 4
since: 2026-08
---

**Rule:** When two things must agree, derive both from one source. Do not fix the place where the bug was noticed; find what is duplicated and collapse it.

**Why:**
- UI registry: a drawer's list of sections and its map of "next step" buttons were two independent lists. A feature toggle knew only the first, so a button opened a disabled feature. Fixed with one registry where each section declares what it requires.
- Props with silent fallbacks: global navigation was passed in by every page. A page that legitimately passed an empty list got an empty mobile menu. It broke three times, each time fixed at one call site; a warning comment next to the prop did not prevent the third. Fixed by building the navigation inside the component and removing the prop.
- Business logic: a scoring formula hardcoded in code diverged from the user-editable scoring model. It divided by an input nobody ever entered, shifting thresholds five-fold without anyone noticing. Separately, a prototype hardcoded one scoring method's questions when users define their own models.
- A mobile game: three independent colour palettes in code produced "catastrophically many inconsistent colours"; the fix was one palette. A test harness links the test files as they are, not copies — otherwise harness and tests report different numbers.

**How to apply:**
1. On the third "it broke somewhere else again", stop and ask what is duplicated.
2. Smells: `x ?? fallback` between "shared" and "specific"; two arrays with the same items in different files; a prop that is almost always the same value; a constant that mirrors a user-editable setting.
3. Fix by moving construction inside the owner, or by a guard test that enumerates the source of truth (and that you have seen fail).
4. Where a user-defined model exists, call the existing mechanism; never re-encode its logic as constants.
5. A comment is not a mechanism.

**Hypothesis (one level up):** two lists that must agree will drift — derive both from one. A hint from docs: a static status snapshot in a project's instructions file rotted twice before it was replaced with pointers to live sources.
