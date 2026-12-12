---
name: lesson
description: Use when a lesson emerges in any project — the user corrects your approach, an incident reveals a non-obvious rule, or the user confirms a non-obvious approach worked. Captures it for later distillation.
---

# Capture a lesson

1. Pick the layer:
   - Only matters for this project's code or product → save it to the project's own memory, stop here.
   - Otherwise → continue.
2. Write ONE file to `${AGENT_BRAIN:-~/Projects/agent-brain}/inbox/`, named `YYYY-MM-DD-<project>-<kebab-slug>.md`:

   ---
   date: YYYY-MM-DD
   project: <project>
   candidate: public | personal
   ---
   **Rule:** one sentence.
   **Why:** the concrete incident or correction.
   **How to apply:** when it kicks in, what to do.

3. One lesson per file. Never edit inbox files written by other sessions.
4. Commit and push the private repo:
   `git -C <brain> add inbox/<file> && git -C <brain> commit -m "inbox: <slug>" && git -C <brain> pull --rebase -q && git -C <brain> push -q`
5. Tell the user in one line what was captured and where.

Never write to the public playbook from this skill.
