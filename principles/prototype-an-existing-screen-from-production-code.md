---
title: Prototype an existing screen from production code
stage: make
scope: domain:design
trigger: before prototyping a screen that already exists in production
kind: rule
seen_in: 2
since: 2026-11
---

**Rule:** Build the prototype on the production components and visual language, from the current main branch. Mark every deviation explicitly and get it confirmed.

**Why:**
- An app home prototype used invented labels where production already had a chain indicator and status badges the owner valued. It read as a proposal to replace them.
- A landing prototype was built on an older prototype. Production had moved on since; several improvements (a hero detail, step labels, a fixed-height element) were lost. The owner: "don't make it worse."

**How to apply:**
1. Read the production components for the screen before drawing anything.
2. Base the prototype on the current main branch, not on the last prototype — that is a snapshot from before later fixes.
3. In the prototype's header, list what is taken from production as is and what differs.
4. Each difference is a question for the owner, not a default.

**General form:** see the universal principle [Start from the current state, not an earlier snapshot](start-from-the-current-state-not-an-earlier-snapshot.md).
