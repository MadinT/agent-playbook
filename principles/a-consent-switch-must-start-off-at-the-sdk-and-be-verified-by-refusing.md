---
title: A consent switch must start off at the SDK and be verified by refusing
stage: verify
scope: tool:firebase
trigger: when putting analytics or crash reporting behind a consent screen
kind: rule
seen_in: 1
since: 2026-09
---

**Rule:** Collection is off by default in the native configuration, and nothing in code turns it on except consent. Verify by refusing consent on a release build and confirming no events leave the device.

**Why:** In a mobile game, analytics events were sent before and without consent. The native SDK's automatic collection was on from launch, and code enabled collection unconditionally in the SDK-ready callback, overriding a refusal.

**How to apply:**
1. Set the collection-disabled defaults in the Android manifest and the iOS plist.
2. Search the code for every call that enables collection; each must be gated on stored consent.
3. On a release build, refuse consent and watch the debug/event stream: nothing must arrive.
4. Re-check after every SDK upgrade.

**Hypothesis (one level up):** a privacy switch is real only if the default is off and nothing re-enables it (domain:software).
