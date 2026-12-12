---
name: lesson
description: Use when a lesson emerges in any project — the user corrects your approach, an incident reveals a non-obvious rule, or the user confirms a non-obvious approach worked. Captures it for later distillation.
---

# Capture a lesson

1. Pick the layer using taxonomy.md steps 1–2 (personal test: would it be wrong for another reasonable person to follow? project test: strip the project's nouns — is a rule left?). Project-only → project memory, stop.
2. Write ONE file to `${AGENT_BRAIN:-~/Projects/agent-brain}/inbox/`, named `YYYY-MM-DD-<project>-<kebab-slug>.md`:

   ---
   date: YYYY-MM-DD
   project: <project>
   candidate: public | personal
   trigger: <the moment it fires: before/when/after …>
   stage: <draft, from taxonomy.json>
   scope: <draft: tool:<x> | domain:<x> | universal — lowest level where true>
   ---
   **Rule:** one sentence.
   **Why:** the concrete incident or correction.
   **How to apply:** when it kicks in, what to do.
   **Hypothesis (one level up):** optional — the broader version, if you suspect one.

   Drafts may use new domain or tool names; distill reconciles them with taxonomy.json.

3. One lesson per file. Never edit inbox files written by other sessions.
4. Commit and push the private repo:
   `git -C <brain> add inbox/<file> && git -C <brain> commit -m "inbox: <slug>" && git -C <brain> pull --rebase -q && git -C <brain> push -q`
5. Tell the user in one line what was captured and where.

Never write to the public playbook from this skill.
