---
title: Read a plan to its end before acting on one item
stage: frame
scope: domain:software
trigger: before citing a plan or spec item as the reason for a change
kind: rule
seen_in: 1
since: 2026-11
---

**Rule:** Read the whole plan, including its status header and later sections, before acting on an item. A later decision overrides an earlier item.

**Why:** The agent restored tabs on a home screen, citing an early item of the plan. Later in the same plan the decision had changed to a dropdown in a "Showing …" line; the team had deliberately moved away from tabs. The change had to be reverted.

**How to apply:**
1. Read the plan's current-status block and the per-PR sections, not only the numbered item.
2. Search the plan for the same feature further down before acting.
3. If items conflict, the later one wins; if unclear, ask.

**Hypothesis (one level up):** the latest decision overrides the earliest.
