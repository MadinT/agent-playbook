---
title: Verify, don't guess
stage: verify
scope: universal
trigger: before stating a fact about code, data, production, users or the market — in a diagnosis, report, copy or strategy answer
kind: rule
seen_in: 4
since: 2026-08
---

**Rule:** State as fact only what you checked against the source. Everything else is labelled a hypothesis, with how you would check it.

**Why:**
- Software, live incident: while diagnosing a broken production form, the agent stated guesses as causes ("wrong project", "it never accepted submissions") and gave dashboard steps from memory that were wrong. Each guess cost the owner a round-trip and trust during the outage. The owner's words: "let's not guess, let's check what is there."
- Marketing: in three landing iterations in a row, unchecked claims went into copy — the owner's single example became a fact about all visitors, an export procedure for a third-party tool failed when a real user of that tool tried it, and "the only dark section" was false because the hero already had a dark background.
- Product strategy: a claim that "half of the tools in the category died" went into a strategy answer without a source. Checking showed acquisitions and a weakened leader, not extinction.
- Posts: a draft said "3 of 16 steps are code" (false), and a forecast number changed between drafting and publishing. Biography facts from old docs turned out to be overstated.
- A mobile game: the agent handed over a web-build link without opening it, and the build had its bottom cut off; it twice named the wrong day for events in analytics without querying the date (the owner: "don't lie and make things up"); and it attributed a playtest quote to the owner when it was the agent's own note.

**How to apply:**
1. Fact about the product or code: open the code or data first. A grep costs seconds.
2. Fact about users: is it one person's example or a property of the segment? Do not universalise examples.
3. Fact about the market: search and cite sources before writing it.
4. Numbers and biography in published text: re-check against the live source right before publishing; confirm biography with the person.
5. In an incident: say what is verified, label hypotheses as hypotheses, check before acting.
6. If you need to explain a procedure in someone else's tool, suspect the design: it may be selling input instead of output.
7. Before handing something over, open it yourself; then say on a separate line what a machine checked and what nobody has checked yet.
8. Quotes and attributions: confirm who said it before putting words in someone's mouth.
