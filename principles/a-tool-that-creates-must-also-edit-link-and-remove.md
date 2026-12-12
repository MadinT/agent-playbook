---
title: A tool that creates must also edit, link and remove
stage: make
scope: tool:mcp
trigger: when designing or extending an agent-facing tool surface
kind: rule
seen_in: 2
since: 2026-09
---

**Rule:** For every entity an agent can create, give it the verbs to update, link and archive it. An agent missing a verb works around it by creating more.

**Why:**
- The tool server could create solutions but not update or archive them. Agents turned "change this" into "create another one", and duplicates piled up.
- A link action existed in the backend but no tool or UI called it; entities that should have been connected stayed orphaned.

**How to apply:**
1. List the entity's lifecycle: create, read, update, move, link, archive, restore. Expose each, or document why not.
2. Apply the same permission checks as the UI, including both sides of a link or move.
3. Archived records: refuse edits with a clear "restore first".
4. Prefer archive over delete for agent-facing tools.
