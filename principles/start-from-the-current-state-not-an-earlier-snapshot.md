---
title: Start from the current state, not an earlier snapshot
stage: frame
scope: universal
trigger: before building on, reviewing or reproducing existing work — code, a prototype, a document, an agreed list
kind: rule
seen_in: 3
since: 2026-06
---

**Rule:** Locate the live version of what you are building on and confirm it is current before you start. A copy, an older prototype or last week's list is a snapshot from before later changes.

**Why:**
- Git: half a day went into re-implementing work that had already been merged; the local base was several PRs behind, and nobody fetched first.
- Design: a landing prototype was built on an older prototype instead of production, and several improvements made since were lost.
- Text and localization: the agent looked for translators' edits in a game's shared text document; it turned out to be a week-old copy of the strings from code with no edits at all. The live edits (hundreds of lines) were in a spreadsheet.
- Store assets: screenshots for an app-store listing were captured from a previous list of frames, not from the set just agreed.

**How to apply:**
1. Ask where the live version is and who edits it now; do not assume the first copy you find is it.
2. Check freshness: last-modified date, last edit, whether it contains changes you know were made.
3. Software: fetch and compare against the remote default branch (see the git principle on base freshness). Design: start from production, not the last prototype.
4. Agreed lists (sets, scopes, frames): re-read the latest agreement right before executing it.
5. If two versions disagree, say so and ask which one is current before merging them.
