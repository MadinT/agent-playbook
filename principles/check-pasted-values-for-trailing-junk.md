---
title: Check pasted values for trailing junk
stage: operate
scope: domain:software
trigger: after pasting a URL, key or secret into a vendor dashboard or environment settings
kind: rule
seen_in: 2
since: 2026-08
---

**Rule:** Values pasted into dashboards pick up stray characters. Read the saved value back and check its last character.

**Why:**
- A webhook URL was saved with a trailing comma; the auth vendor called a path that did not exist, and sign-ups never reached the database.
- Several environment variables (a database URL and service keys) carried a trailing newline, breaking connections in some environments.

**How to apply:**
1. After saving, view the stored value; check the first and last characters.
2. Prefer setting values via CLI with explicit quoting over copy-paste from chat or docs.
3. When an integration silently does nothing, check the configured URL and keys for invisible trailing characters first.
