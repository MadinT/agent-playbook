---
title: Audit the current state before planning
stage: plan
scope: domain:software
trigger: before proposing a plan, a spec or a configuration change
kind: rule
seen_in: 2
since: 2026-08
---

**Rule:** Read the implementation and the live configuration before drawing conclusions. Make "inspect current state" the first step of the plan, not something inferred from names and types.

**Why:**
- Spec: an isolation spec listed gaps from type names and component code. The implementation had not queried that data for a long time, so one "gap" was not real; and a twelfth entry point that read the protected table was missed. It was found only by a full walk of the code. Both misses came from reasoning about the mechanism instead of reading it.
- Ops: the agent advised turning off a database setting, assuming production did not have it. Production had a trigger enforcing it; a schema comparison caught it.

**How to apply:**
1. Claims like "X covers all Y" are checked by reading all Y.
2. Find entry points by "code touches the table", not "file is named like".
3. Before advising a configuration change, compare against production, not the dev copy or memory.
4. If the audit contradicts a spec already sent for review, correct the spec and say so plainly.
5. Keep living state artifacts current so the audit does not mean rereading all the code each time.

**Hypothesis (one level up):** inspect what is, not what it is called.
