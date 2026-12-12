---
title: Don't build while your own questions are open
stage: ship
scope: domain:software
trigger: before starting a costly build or release while questions you asked about the same work are still unanswered
kind: rule
seen_in: 1
since: 2026-10
---

**Rule:** If you have asked the owner questions about the work, wait for every answer before starting a build or release that is expensive to redo.

**Why:** A mobile build went to a beta track while the agent's own questions about it were still open. The answers changed the build, so a second one was needed — another half hour, and a burned version number. The rule was then applied twice more in the same project.

**How to apply:**
1. Before a build, release or upload, list the questions you asked about this work.
2. Any unanswered: wait, or ask the owner whether to go ahead without them.
3. Cheap, reversible steps (local builds, drafts) can go ahead.

**Hypothesis (one level up):** don't spend on an expensive step while its inputs are still open.
