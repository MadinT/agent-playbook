---
title: A check covers only what it exercises
stage: verify
scope: domain:software
trigger: before reporting "verified" or trusting a green CI run
kind: rule
seen_in: 4
since: 2026-05
---

**Rule:** A passing check proves only the path it actually ran. Before saying "verified", name the path you exercised and ask which mode, runtime or environment users hit that the check did not.

**Why:**
- Build vs dev: a routing conflict passed the production build and CI but crashed the dev server for weeks.
- Test runtime vs real runtime: a binary-processing library touched browser globals at import time. Tests ran in a browser-like environment that provides them; production ran on Node and crashed on the first import.
- Mocked guard: unit tests mocked an origin check, or sent requests without the header a browser sends. A missing environment variable silently defaulted to localhost and blocked every browser POST to guarded routes on production, while hundreds of tests stayed green.
- Real database only: a recursive row-level security policy is invisible to unit tests; only queries under the real role against a real database showed it.

**How to apply:**
1. When reporting, say what was exercised: "unit tests with the guard mocked" is not "the form works". A screenshot of a form is not a check of the form.
2. For each new dependency or config path, add a check in the real runtime (e.g. a smoke test that imports server modules in a Node environment).
3. Run the mode users run: dev and build, browser path with real headers, real database for policies.
4. After a deploy, run a smoke check against production for critical paths.
5. Fail the build when required environment variables are missing instead of defaulting silently.

**Hypothesis (one level up):** a check covers only what it checks — in any kind of work. All four cases so far are software.
