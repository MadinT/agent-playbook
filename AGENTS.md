# Agent playbook

Universal working principles for coding agents. Agent-neutral: works with any harness that reads AGENTS.md.
Project-specific rules belong in the project. Personal context belongs in a private layer, never here.

## Principles
<!-- principles:start -->
**frame**
- [Calibrate subjective writing on a sample first](principles/calibrate-subjective-writing-on-a-sample-first.md) — before writing creative text whose brief is adjectives ("livelier", "show character", "in the same style")
- [Start from the current state, not an earlier snapshot](principles/start-from-the-current-state-not-an-earlier-snapshot.md) — before building on, reviewing or reproducing existing work — code, a prototype, a document, an agreed list
**decide**
- [Only an explicit pick is approval](principles/only-an-explicit-pick-is-approval.md) — before acting on a change the decision-owner did not explicitly request or pick — your own recommendation, a note in a prototype, a reply that restates the goal
- [Surface structural decisions as options; wait for a pick](principles/surface-structural-decisions-as-options-wait-for-a-pick.md) — before building something that locks in a structural choice — schema, core type, component boundary, file split, how a screen behaves
**make**
- [Concrete beats category](principles/concrete-beats-category.md) — when drafting text a reader must react to — copy, interview questions, posts, headlines
- [For a new language or audience, rewrite from its own idea](principles/for-a-new-language-or-audience-rewrite-from-its-own-idea.md) — before adapting a text to another language or another audience
- [Verify what you copy](principles/verify-what-you-copy.md) — before reusing an existing pattern, snippet or phrase as the base for new work
**verify**
- [A check covers only what it exercises](principles/a-check-covers-only-what-it-exercises.md) — before reporting "verified", "tested" or "approved", or trusting a green check
- [Verify, don't guess](principles/verify-dont-guess.md) — before stating a fact about code, data, production, users or the market — in a diagnosis, report, copy or strategy answer
**operate**
- [Edit a shared document in place, never replace it wholesale](principles/edit-a-shared-document-in-place-never-replace-it-wholesale.md) — before changing a document or record that others also edit
**communicate**
- [Write in the reader's vocabulary](principles/write-in-the-readers-vocabulary.md) — when reporting status or offering options to someone outside your working vocabulary
Domain and tool principles: principles/INDEX.md
<!-- principles:end -->

## Learning loop
1. A lesson is: the user corrected your approach, an incident exposed a non-obvious rule, or the user confirmed a non-obvious approach worked.
2. Capture it immediately with the `lesson` skill. Project-only lessons go to the project's memory; everything else goes to the private inbox.
3. Never edit this repo directly during project work. Lessons reach it only through the `distill` skill as a pull request the owner merges.
4. Promotion rule: file each lesson at the lowest level where it is true (tool → domain → universal); moving up a level needs confirmation in two distinct contexts. Full rules: taxonomy.md.
5. Keep this file under 80 lines. Detail lives in principles/.
