---
title: Activation must not send the user to fetch an export
stage: decide
scope: domain:product
trigger: when designing onboarding or any activation flow
kind: rule
seen_in: 1
since: 2026-09
---

**Rule:** Onboarding starts from what the user knows by heart. Never require a file or export from another tool before the product has shown value; an upload may be an optional side path.

**Why:** An import-first onboarding wizard was rejected. The buyer holds goals and top initiatives in their head; the backlog lives with other people in other tools. Asking for a file mid-onboarding means switching tabs, searching, and dropping off before seeing anything ("where do I even pull it from?").

**How to apply:**
1. Ask for what the user can type from memory: one main goal, a few initiatives, one per line.
2. Turn that into a live, useful screen immediately.
3. Put file import behind an optional link.
4. Invite the people who hold the detailed data later, from inside the product.

**Hypothesis (one level up):** don't demand work before showing value. Also seen in marketing: imperatives aimed at the visitor in a hero. Not yet confirmed: in a mobile game a hero-selection screen before play was removed, a separate tutorial level moved inside the campaign, and the store-rating prompt waits until after the second chapter and a won shift — but the owner explained these by confusion and inefficiency, not by "value first", so they are not counted.
