---
title: Show UI options as a switchable prototype on the same data
stage: decide
scope: domain:design
trigger: when asking someone to choose between layouts or behaviours
kind: heuristic
seen_in: 2
since: 2026-11
---

**Rule:** Put all options into one clickable prototype with an "Option 1 / 2 / 3" switch, on the same data, and ask for the choice there. Text or ASCII previews do not let a visual decider judge a screen.

**Why:**
- ASCII previews of screen layouts in a multiple-choice question were rejected twice: "I can't understand it like this." Building only one variant without a choice also failed.
- A mobile game: caption options shown as ASCII previews got "show them on real screenshots at full size" — and no need to wait for the phone. An HTML page with full-screen mockups built from a real capture worked. An icon is shown at its real sizes and masks (e.g. 96 and 48 px, round mask); a background is shown inside a sketch of the whole screen, not bare.

**How to apply:**
1. Same data in every option, so the difference is only the layout or behaviour.
2. One switch at the top; no separate files to compare.
3. Under each option, one line on its trade-off.
4. Show the option in its real context and size: a full screen built from a real capture, an icon at store sizes with its mask.
5. Options still come before building (see surfacing structural decisions); this changes only the medium.

**Hypothesis (one level up):** show options in the medium the decider judges in.
