---
title: Treat a native SDK and its release symbols as a set
stage: operate
scope: domain:software
trigger: when upgrading, re-importing or cleaning up a multi-part native SDK or its build outputs
kind: checklist
seen_in: 1
since: 2026-08
---

**Rule:** All parts of a multi-part SDK must be on one version; symbols of a shipped build are an artifact, not cache; and SDK calls stay on the thread the engine requires.

**Why:** In a mobile game:
- Re-importing one part of a multi-part SDK from a newer archive left two versions of the shared core side by side. Such a mix sometimes builds and then crashes on the device — worse than an honest build error.
- During disk cleanup the agent nearly deleted the build folder holding the symbols of the build in testing; without them, testers' crashes are unreadable addresses.
- Calling the SDK off the engine's main thread contributed to a startup deadlock.

**How to apply:**
1. After any SDK import, list the version of every part; they must match.
2. Keep symbols for every build in testers' or users' hands; delete only outputs of throwaway verification builds.
3. Call the SDK only from the thread its docs and the engine require.
4. Document where the SDK lives if it is not in version control, so a cleanup does not remove it.
