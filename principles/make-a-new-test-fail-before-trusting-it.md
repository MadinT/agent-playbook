---
title: Make a new test fail before trusting it
stage: verify
scope: domain:software
trigger: after writing a test or a guard
kind: rule
seen_in: 4
since: 2026-08
---

**Rule:** A test you have never seen fail is unverified. Break the code it protects (revert the fix, mutate the input) and watch it go red before you rely on it.

**Why:**
- UI: the first test for an auto-grow fix passed in the test DOM, where nodes attach immediately, while the real bug was a node attached later. Only a mutation showed the test could not fail.
- Guards: a guard test that enumerates a source of truth (every column of a table must be classified before it can be published) is only useful if it reddens on a new, unclassified column. That had to be checked explicitly.
- Security: origin-guard and invite-URL tests asserted their own mocks — they passed on code that was broken in production.
- A mobile game: a grammatical-gender linter, an animation-clock test and a "first visitor arrives at once" guard were each trusted only after planting the error they catch. Crash-report delivery was verified with a deliberate crash from a temporary button — monitoring needs the same check.

**How to apply:**
1. Write the test, then revert or break the fix and run it: it must fail for the right reason.
2. Restore the fix: it must pass.
3. If a test mocks the thing under test, it tests the mock. Replace it with one that drives the real path.
4. Enumeration guards: add a deliberately unclassified item once and confirm the guard fails.
5. Monitoring and alerting: trigger one real event (a deliberate crash, a test alert) and see it arrive.

**Hypothesis (one level up):** a safeguard you have never seen trip is untested.
