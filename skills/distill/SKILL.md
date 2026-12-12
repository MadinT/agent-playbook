---
name: distill
description: Use when the user asks to distill lessons, or the session-start hook reports a full inbox. Sorts inbox lessons into public principles (via PR), personal notes, project memory, or drops them.
---

# Distill the inbox

1. Read every file in `<brain>/inbox/`, the playbook's AGENTS.md index and principles/, and `<brain>/lessons/`.
2. Propose one verdict per lesson as a table:
   - **public** — domain-independent, or seen in two projects → new principle or update
   - **merge** — duplicates an existing principle → add the incident to its Why / Seen in
   - **personal** — about the owner (voice, preferences, bio) → `<brain>/profile/` or `<brain>/lessons/`
   - **project** — belongs to one project → move into that project's memory
   - **drop** — one-off
3. Wait for the user to approve the table. Do not act on unapproved rows.
4. Public and merge rows: write in English; strip names, products, clients, identifying numbers. Format:

   # <Title>
   **Rule:** … **Why:** … **How to apply:** … **Seen in:** N projects (since YYYY-MM)

   Branch `distill/YYYY-MM-DD` in the playbook, update the AGENTS.md index, run `scripts/check-leaks.sh`, open a PR with `gh pr create`. Never push to main. The owner merges.
5. Personal rows: commit directly to agent-brain.
6. Delete processed inbox files in the same agent-brain commit.
7. A new top-level rule in either AGENTS.md is proposed explicitly; playbook core stays ≤80 lines, brain core ≤60.

`<brain>` = `${AGENT_BRAIN:-~/Projects/agent-brain}`; the playbook = `${AGENT_PLAYBOOK:-~/Projects/agent-playbook}`.
