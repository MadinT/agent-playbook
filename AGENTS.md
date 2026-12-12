# Agent playbook

Universal working principles for coding agents. Agent-neutral: works with any harness that reads AGENTS.md.
Project-specific rules belong in the project. Personal context belongs in a private layer, never here.

## Principles
<!-- principles:start -->
_No principles yet._
Domain and tool principles: principles/INDEX.md
<!-- principles:end -->

## Learning loop
1. A lesson is: the user corrected your approach, an incident exposed a non-obvious rule, or the user confirmed a non-obvious approach worked.
2. Capture it immediately with the `lesson` skill. Project-only lessons go to the project's memory; everything else goes to the private inbox.
3. Never edit this repo directly during project work. Lessons reach it only through the `distill` skill as a pull request the owner merges.
4. Promotion rule: file each lesson at the lowest level where it is true (tool → domain → universal); moving up a level needs confirmation in two distinct contexts. Full rules: taxonomy.md.
5. Keep this file under 80 lines. Detail lives in principles/.
