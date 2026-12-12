---
title: Write the decision criterion before reading the data
stage: decide
scope: domain:product
trigger: before analysing data meant to choose between hypotheses
kind: rule
seen_in: 1
since: 2026-10
---

**Rule:** Before looking at the numbers, write down which result means which decision, including the grey zone and the minimum sample.

**Why:** A mobile game's store conversion was low, with hypotheses "the game doesn't hold players" versus "the packaging (icon, title, page) doesn't convert". The criterion was written first: below one day-1 retention threshold the game is the problem, above a higher one (plus day-7 and session-length thresholds) packaging is, in between is a grey zone — on a minimum number of new players, excluding the team.

**How to apply:**
1. List the hypotheses and the decision each would lead to.
2. For each, write the metric thresholds, the grey zone and the minimum sample.
3. Record who is excluded (team, test devices) and the date range.
4. Only then query; report against the written criterion.
