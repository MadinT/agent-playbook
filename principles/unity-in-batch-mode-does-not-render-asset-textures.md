---
title: Unity in batch mode does not render asset textures
stage: verify
scope: tool:unity
trigger: before judging visuals from a screenshot made by Unity launched from the command line
kind: rule
seen_in: 1
since: 2026-07
---

**Rule:** A screenshot from Unity in batch/CLI mode is not evidence about visuals: asset textures are not drawn. From the CLI check only presence, coordinates and draw order, through logs.

**Why:** Three times in a mobile game a CLI screenshot "proved" that objects were missing. None of the asset textures were being drawn at all; the objects were there.

**How to apply:**
1. In batch mode, log the existence, position, sorting layer and order of the objects you care about.
2. Judge appearance only from a running editor, a device build, or a capture from the target device.
3. Say in reports which of the two you used.

See also the universal principle "A check covers only what it exercises".
