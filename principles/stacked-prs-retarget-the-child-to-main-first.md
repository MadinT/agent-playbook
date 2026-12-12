---
title: "Stacked PRs: retarget the child to main first"
stage: ship
scope: tool:git
trigger: before merging (with branch delete) or force-pushing the base branch of a stacked PR
kind: rule
seen_in: 2
since: 2026-09
---

**Rule:** Retarget the child PR to main before you merge its base with branch deletion or force-push the base.

**Why:**
- Merging the base with `--delete-branch` deleted the branch, and GitHub closed the child PR for good. A closed PR whose base is gone cannot be reopened or retargeted; a new PR was needed and the review thread was lost.
- CI was configured to run only on PRs into main, so after a force-push of the base, the child PR got no CI until it was retargeted.

**How to apply:**
1. `gh pr edit <child> --base main` before merging the base.
2. Or merge the base without `--delete-branch` and delete the branch after retargeting.
3. If CI does not start on a stacked PR, check its base branch.
