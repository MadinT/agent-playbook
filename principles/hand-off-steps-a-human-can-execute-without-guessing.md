---
title: Hand off steps a human can execute without guessing
stage: communicate
scope: domain:software
trigger: when giving someone setup or recovery steps to run — environment variables, dashboards, connection strings
kind: checklist
seen_in: 1
since: 2026-11
---

**Rule:** Every step must be executable as written: the exact menu path, every value fully assembled, and every choice the UI will ask for already made.

**Why:** During a production incident the agent sent a redeploy step pointing to the wrong menu (it lives in a deployment's menu, not the project's), left out whether a variable is secret or plain config, and gave half-assembled values. Each gap cost a round-trip during an outage. The owner: "why do you skip steps?!"

**How to apply:**
1. Give the direct URL and the exact menu path; verify it against the current UI or docs.
2. Give values fully assembled — a connection string as the whole template with exactly which part to replace.
3. State every choice the form asks: variable type (secret vs plain), environment(s), whether a redeploy is needed (build-time public variables need one).
4. Note sign-in requirements and private repos.
5. End with a check the person can run to confirm it worked.
