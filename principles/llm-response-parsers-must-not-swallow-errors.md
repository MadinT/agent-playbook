---
title: LLM response parsers must not swallow errors
stage: make
scope: tool:llm-api
trigger: when parsing structured output from an LLM API
kind: rule
seen_in: 1
since: 2026-10
---

**Rule:** A response that does not parse is a failure, not an empty result. Check the stop reason first; a `max_tokens` stop means truncated output.

**Why:** Importing a one-hour interview transcript returned "no items". The whole text went to the model in one request, the output hit a 2,048-token cap, the truncated JSON was parsed into `[]`, and the user saw "nothing found" — while the attempt still counted against their quota. The feature had been broken for long inputs since launch; nobody noticed because nobody had sent a long text.

**How to apply:**
1. Before parsing, check the stop reason; treat `max_tokens` as an error (or continue/retry with more room).
2. Parse failure → mark the job failed, do not charge quota, log the raw output.
3. Split long inputs into chunks; size output limits for the largest realistic case.
4. Track stop reason and output tokens per call so truncation is visible in analytics.
