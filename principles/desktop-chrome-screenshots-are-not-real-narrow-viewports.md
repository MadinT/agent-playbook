---
title: Desktop Chrome screenshots are not real narrow viewports
stage: verify
scope: tool:chrome
trigger: before trusting a mobile-width screenshot taken from desktop or headless Chrome
kind: rule
seen_in: 2
since: 2026-06
---

**Rule:** Chrome clamps window width. A headless `--window-size=390,…` or a resized window does not render at 390 px. Emulate device metrics or constrain a container instead.

**Why:**
- Headless Chrome clamped a 390 px window to about 500 px and scaled the result into a 390 px image, showing a fake horizontal overflow. A cycle went into "fixing" a layout that was fine at a real 390 px.
- Resizing a real window through DevTools Protocol stopped at about 714 px; pushing the window partly off-screen made screenshots fail entirely.

**How to apply:**
1. Use DevTools Protocol `Emulation.setDeviceMetricsOverride({width: 390, …})` for true widths.
2. Or render the page in an iframe or container narrowed to the target width.
3. Measure (element widths, overflow) instead of judging from a scaled image.
4. A real phone is still the final check.
