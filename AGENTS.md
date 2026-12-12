# Agent playbook

Universal working principles for coding agents. Agent-neutral: works with any harness that reads AGENTS.md.
Project-specific rules belong in the project. Personal context belongs in a private layer, never here.

## Principles
<!-- index: one line per principle — `- [Title](principles/slug.md) — one-line hook` -->

## Learning loop
1. A lesson is: the user corrected your approach, an incident exposed a non-obvious rule, or the user confirmed a non-obvious approach worked.
2. Capture it immediately with the `lesson` skill. Project-only lessons go to the project's memory; everything else goes to the private inbox.
3. Never edit this repo directly during project work. Lessons reach it only through the `distill` skill as a pull request the owner merges.
4. Promotion rule: a lesson becomes a principle when it is domain-independent or has shown up in two projects.
5. Keep this file under 80 lines. Detail lives in principles/.
