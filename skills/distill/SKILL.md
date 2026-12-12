---
name: distill
description: Use when the user asks to distill lessons, or the session-start hook reports a full inbox. Sorts inbox lessons into public principles (via PR), personal notes, project memory, or drops them.
---

# Distill the inbox

1. Read every file in `<brain>/inbox/`, the playbook's taxonomy.md and taxonomy.json, principles/INDEX.md and the relevant principles, and `<brain>/lessons/`.
2. Run taxonomy.md's sorting algorithm on each lesson and propose the verdicts as a table. For each lesson show: layer (public / personal / project / drop), scope, stage, trigger, and merge-target or new.
   - **public** — passes the sorting algorithm at the proposed scope → new principle
   - **merge** — same trigger and action as an existing principle → add the case to its Why, increment `seen_in`
   - **personal** — fails the personal test → `<brain>/profile/` or `<brain>/lessons/`
   - **project** — nothing left after stripping project nouns → move into that project's memory
   - **drop** — one-off
3. Wait for the user to approve the table. Do not act on unapproved rows.
4. Public and merge rows: write in English; strip names, products, clients, identifying numbers. Write each file `principles/<kebab-title>.md` with the full frontmatter from taxonomy.md and the Rule / Why / How to apply body. New domains or tools go into `taxonomy.json` in the same PR.

   Branch `distill/YYYY-MM-DD` in the playbook. Then run `python3 scripts/build_index.py`, `python3 scripts/build_index.py --check` and `scripts/check-leaks.sh`, and open a PR with `gh pr create`. Never push to main. The owner merges.
5. Personal rows: commit directly to agent-brain.
6. Delete processed inbox files in the same agent-brain commit.
7. A new top-level rule in either AGENTS.md is proposed explicitly; playbook core stays ≤80 lines, brain core ≤60.

`<brain>` = `${AGENT_BRAIN:-~/Projects/agent-brain}`; the playbook = `${AGENT_PLAYBOOK:-~/Projects/agent-playbook}`.
