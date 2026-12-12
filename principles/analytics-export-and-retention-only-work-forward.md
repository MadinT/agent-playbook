---
title: Analytics export and retention only work forward — set and verify them where you query
stage: operate
scope: domain:software
trigger: before collecting data you will analyse later (export, retention, streaming)
kind: rule
seen_in: 1
since: 2026-10
---

**Rule:** Turn on export and set retention before the data starts flowing — they cannot be applied retroactively. Verify the retention on the store you will actually query, per platform.

**Why:** In a mobile game, export and retention were enabled before the build went out, because they cannot be backfilled. But the "14 months" was the analytics product's own setting; the warehouse dataset had a 60-day table expiry, and the first table would have been deleted within two weeks. Separately, export for the second platform was off — hence "no iOS events".

**How to apply:**
1. Before release: enable export for every platform and app.
2. Check retention or expiry on the warehouse dataset and tables themselves, not only in the analytics UI.
3. After the first day, query the warehouse for events from each platform.
