# Taxonomy

How principles are filed, found and promoted. Closed vocabularies live in `taxonomy.json`.

## Layers

1. **Public playbook (this repo).** Universal, domain and tool principles.
2. **Private personal layer (not in this repo).** Preferences, voice, bio, reporting format, raw lessons.
3. **Project memory (in each project).** Rules that only make sense inside that project.

## Facets

Every principle in `principles/` starts with this frontmatter:

```yaml
---
title: Verify, don't guess
stage: verify          # one of taxonomy.json stages
scope: universal       # universal | domain:<name> | tool:<name>, names from taxonomy.json
trigger: before asserting a fact about code, data or production
kind: rule             # one of taxonomy.json kinds
seen_in: 2             # distinct contexts where it was confirmed (integer >= 1)
since: 2026-08         # YYYY-MM first seen
---
```

The body must contain `**Rule:**`, `**Why:**` and `**How to apply:**`. `**Hypothesis (one level up):**` is optional.

The trigger is the most important field: it is how an agent knows the principle applies. Write it as a moment ("before…", "when…", "after…"), never a topic.

## Sorting algorithm

Run this for every new lesson:

1. **Personal?** Would it be wrong for another reasonable person to follow this rule? Yes: it belongs in the private personal layer (preferences, voice, bio, reporting format).
2. **Project-only?** Strip the project's own nouns (product, client, codebase). No rule left: project memory. A rule left: continue; the project case becomes an example.
3. **Lowest true level: tool, then domain, then universal.** Noun-replacement test: swap the tool for any tool in the domain, then the domain for any kind of work. If it is still true, it may go up. Example: "route collisions in Next.js pass build but crash dev" (`tool:nextjs`) becomes "green CI does not mean the mode users run works" (`domain:software`), which becomes "a check covers only what it checks" (`universal`).
4. **Promotion requires evidence.** Moving up one level needs confirmation in 2 distinct contexts (`seen_in` >= 2 at the target level). Until then keep the principle at the lower level and write the higher version as `**Hypothesis (one level up):**`.
   A **distinct context** is a different project, or — inside one project — a different situation type: another tool, area or stage. Repeats of the same kind of incident count once.
5. **Stage** is the moment its trigger fires. Exactly one primary stage.
6. **Duplicate** means same trigger and same action as an existing principle. Merge: add the case to Why and increment `seen_in`. Do not create a new file.
7. **New domain or tool:** add it to `taxonomy.json` with a one-line definition, in the same PR. Never create near-synonyms of existing names; check the definitions first.

## Loading

`AGENTS.md` lists only `scope: universal` principles. They are always loaded; keep the core at 80 lines or fewer. Domain and tool principles are listed in `principles/INDEX.md`; an agent reads the relevant section when working in that domain or with that tool.

## File naming

`principles/<kebab-title>.md`, one principle per file. The index is generated: run `python3 scripts/build_index.py`. Never edit generated blocks by hand. `python3 scripts/build_index.py --check` verifies they are current (CI runs it).
