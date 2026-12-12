---
title: Keep tool input schemas JSON-safe
stage: verify
scope: tool:mcp
trigger: when adding or changing a tool's input schema
kind: rule
seen_in: 1
since: 2026-08
---

**Rule:** One tool whose schema cannot convert to JSON Schema can break the whole tool list. Use only JSON-native types on the wire (dates as ISO strings) and test that every schema converts.

**Why:** A date type (`z.date()` / `z.coerce.date()`) in one tool's input schema broke the SDK's JSON-Schema conversion, and `tools/list` failed in production — the client saw no tools at all.

**How to apply:**
1. Dates and other rich types: accept strings, parse inside the handler.
2. Add a CI test that converts every tool's input schema to JSON Schema (e.g. `z.toJSONSchema`) and fails on error.
3. After deploying a schema change, call `tools/list` against production.
