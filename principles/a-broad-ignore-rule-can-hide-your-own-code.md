---
title: A broad ignore rule can hide your own code
stage: make
scope: domain:software
trigger: when adding or widening a .gitignore rule over a directory that may hold your own files
kind: rule
seen_in: 1
since: 2026-09
---

**Rule:** Ignore the specific vendor files, not the whole directory. Guard the files you own with a test that fails when they are missing from the repository.

**Why:** In a mobile game, a whole native-plugins directory was ignored to keep a large vendor SDK out of git. The project's own native plugin sat in the same directory and silently dropped out of the repository. On a fresh clone this was not a compile error but a native link failure twenty minutes into the build, because the call into the native code is invisible to the compiler.

**How to apply:**
1. Before ignoring a directory, list what is in it and who owns each file.
2. Ignore by vendor subfolder or filename pattern; add explicit `!` exceptions for your files.
3. Add a guard (test or CI step) that checks the files you own are tracked.
4. Build from a fresh clone at least once after changing ignore rules.
