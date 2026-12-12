---
title: A check covers only what it exercises
stage: verify
scope: universal
trigger: before reporting "verified", "tested" or "approved", or trusting a green check
kind: rule
seen_in: 5
since: 2026-05
---

**Rule:** A passing check proves only the path, medium and environment it actually ran in. Before saying "verified", name what you exercised and ask where the real audience meets the work that the check did not reach.

**Why:**
- Build vs dev: a routing conflict passed the production build and CI but crashed the dev server for weeks.
- Test runtime vs real runtime: a binary-processing library touched browser globals at import time. Tests ran in a browser-like environment that provides them; production ran on Node and crashed on the first import.
- Mocked guard: unit tests mocked an origin check, or sent requests without the header a browser sends. A missing environment variable silently defaulted to localhost and blocked every browser POST to guarded routes on production, while hundreds of tests stayed green.
- Real database only: a recursive row-level security policy is invisible to unit tests; only queries under the real role against a real database showed it.
- A mobile game, four ways in one project: a game engine launched from the command line does not render asset textures, so screenshots "proved" three times that objects were missing; a console test harness and the real engine runtime disagreed on edge-case seeds; a web build hid an empty strip that showed on a tall phone screen; and **sound effects approved by ear on a desktop turned out "simply awful" in the game on the phone** — the same failure outside software.

**How to apply:**
1. When reporting, say what was exercised and where: "unit tests with the guard mocked" is not "the form works"; "approved on desktop speakers" is not "sounds right in the game". A screenshot of a form is not a check of the form.
2. Judge in the medium and environment the audience uses: the phone, the real speaker, the printed page, the live site, the real runtime.
3. Software: for each new dependency or config path, add a check in the real runtime (e.g. a smoke test that imports server modules in a Node environment); run dev and build, the browser path with real headers, a real database for policies.
4. After shipping, run a smoke check against the live thing for critical paths.
5. Fail loudly when a required input is missing (e.g. environment variables) instead of defaulting silently.
6. When a harness and the real thing disagree, the real thing wins; do not tune results right up to a threshold the harness measures.
