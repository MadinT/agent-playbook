---
title: Store uploads burn version numbers; retry only the failed step
stage: ship
scope: tool:app-stores
trigger: when uploading a build to Google Play Console or App Store Connect
kind: checklist
seen_in: 1
since: 2026-10
---

**Rule:** A version code that has been uploaded is used up, even if the release is never submitted. A server error on upload is a store-side problem: retry the upload step, do not rebuild.

**Why:** Releasing a mobile game: an uploaded but unsubmitted build still consumed its version number. The App Store upload failed three times with HTTP 502 and succeeded on the fourth try twenty minutes later with no changes; the archive did not need rebuilding. The vendor's status page showed nothing — its last upload entry was a week old and was misread as current.

**How to apply:**
1. Bump the version code before every upload; never reuse one.
2. On 5xx during upload, retry the upload alone with the same archive and export options, after a pause.
3. Do not take the vendor status page's silence, or an old entry, as current status.
