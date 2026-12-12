---
title: Diagnose a hang from the stacks of all threads first
stage: verify
scope: domain:software
trigger: when an app freezes with no exception and the process stays alive
kind: checklist
seen_in: 1
since: 2026-08
---

**Rule:** A freeze without a crash is usually a thread waiting on another. Dump the stacks of all threads before bisecting or guessing at the environment.

**Why:** A mobile game froze on its third or fourth frame on one phone. Time went into bisecting, the graphics API and the vendor's OS skin. A dump of all thread stacks (triggered by a signal, then symbolicated) named the culprit at once: a deadlock in an SDK's static initialisation between the main thread and a worker.

**How to apply:**
1. Reproduce the hang and keep the process alive.
2. Dump all thread stacks (send the platform's dump signal, attach a debugger, or use the OS's tooling) and symbolicate them.
3. Look for two threads each waiting on something the other holds, or the main thread blocked on a lock or a sync call.
4. Only if the stacks show nothing, bisect or vary the environment.
