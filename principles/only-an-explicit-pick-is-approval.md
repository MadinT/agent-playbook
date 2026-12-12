---
title: Only an explicit pick is approval
stage: decide
scope: universal
trigger: before acting on a change the decision-owner did not explicitly request or pick — your own recommendation, a note in a prototype, a reply that restates the goal
kind: rule
seen_in: 3
since: 2026-09
---

**Rule:** Approval is the owner naming the option or the change. A reply that states a goal, a recommendation in your report or a line in a prototype note is not a pick. Keep existing behaviour by default.

**Why:**
- After the agent offered three UX options, the owner answered with the goal ("I must be able to open any item from here") without naming one. The agent took it as approval of its own recommendation and started work. The owner wanted different behaviour and had asked for its downsides first.
- Porting a landing page, the agent shipped two behaviour changes from its own audit, mentioned only in the prototype's side note: an animation stopped looping and a hero visual moved below the call to action on phones. Nobody asked for either; both were caught on production and reverted. Silent changes cost more trust than the fix gained.
- A mobile game, several situations: recolouring an indicator, the agent also removed emoji the owner had only criticised, not asked to remove; one narrow complaint about the bottom of a screen became a rebuild of the whole bar, which was reverted; the agent chose an icon variant itself and replaced the asset files before showing it; "do it the way you suggested" during a wireframe discussion was taken as an order to write code, when it meant "show that variant". A self-invented precondition ("after proofreading") was also treated as permission to write draft cards into a product tool, when only a direct command was.

**How to apply:**
1. If the owner has not named an option, ask which one, or show how their words map onto the options.
2. Before porting a prototype, diff production against the prototype (not against an older prototype) and list every change to existing behaviour or layout that was not explicitly requested.
3. Get a yes on that list. Anything without a yes keeps production behaviour.
4. Fix the one thing that was named, minimally; propose a wider rebuild separately and wait.
5. In a design discussion, "do it" means "show it"; approving a picture is not permission to change code or replace assets.
