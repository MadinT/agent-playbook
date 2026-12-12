---
title: Check narrow viewport and every reuse site before merging UI
stage: verify
scope: domain:design
trigger: before merging any UI or UX change
kind: checklist
seen_in: 2
since: 2026-08
---

**Rule:** A UI change is verified only on a narrow (phone) viewport and in every place the changed component appears — not only the screen you edited.

**Why:**
- Three rounds in a row of the owner's phone screenshots caught sections nobody had touched: tables showing IDs instead of names (fixed column widths), an empty mobile menu, a settings page squeezed into one column by a fixed sidebar. An entity had two different drawers, and a new field reached only one.
- A mobile game: visual fixes were trusted only from a screenshot on the target phone, not from a web build or reasoning. Three times in one session a "fixed" element looked different on the device (a selection frame was a filled square, a ring was hidden by a border, stars overlapped). After a layout change, capture exactly the place that changed.

**How to apply:**
1. List every screen and drawer that renders the component (search for its usages). An entity may have more than one drawer.
2. Check each at a phone width (≤ 767 px) and at desktop.
3. Make sure your screenshot is a real narrow viewport (see the Chrome principle on screenshots).
4. The real device is the final judge; ask the owner for a phone screenshot when in doubt.
5. Installed apps / PWAs: add them to the list as they appear.

**Hypothesis (one level up):** a change is verified only where you looked — check every consumer.
