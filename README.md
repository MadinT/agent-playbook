# agent-playbook

Working principles for AI coding agents, learned on real projects and sorted so they still apply when the next project is something else entirely.

**68 principles · 11 always loaded · each one traced to an incident · agent-neutral (AGENTS.md)**

## Why this exists

Every new project starts the same way: you re-explain who you are, how you work, and the mistakes the agent already made last month. The lessons stay behind in the old project's memory, and the next project pays for them again.

This repo is the part that should travel. It holds lessons that held up beyond the project that taught them, written as rules an agent can act on, each with the incident that earned it.

## What a principle looks like

```markdown
---
title: Verify, don't guess
stage: verify
scope: universal
trigger: before stating a fact about code, data, production, users or the market
kind: rule
seen_in: 4
since: 2026-08
---
**Rule:** State as fact only what you checked against the source. Everything else is a hypothesis, with how you would check it.
**Why:** the incidents, anonymised.
**How to apply:** concrete checks.
```

- **trigger** — the moment the rule fires. A rule the agent can't place in time is never applied.
- **scope** — the lowest level where it is true: `tool:<x>` → `domain:<x>` → `universal`.
- **seen_in** — distinct contexts that confirmed it. Moving up a level takes two.

## How it is organised

One flat folder, facets instead of folders. A new domain — a new platform, a sales channel, an offline business — adds one word to `taxonomy.json`, not a new structure.

| Scope | Count | Loaded |
|---|---|---|
| universal | 11 | every session, via `AGENTS.md` |
| domain: software, marketing, product, design, research, localization | 40 | on demand, from `principles/INDEX.md` |
| tool: git, chrome, postgres, mcp, app-stores, unity, nextjs, llm-api, firebase | 17 | on demand |

Stages are closed and domain-free: frame · decide · plan · make · verify · ship · operate · communicate · learn. They fit a code review and a shop opening equally well.

## The learning loop

1. **Capture.** When the user corrects the agent, an incident exposes a rule, or a non-obvious approach is confirmed, the `lesson` skill writes it to a private inbox — with a trigger and a draft scope.
2. **Distill.** The `distill` skill sorts the inbox with the algorithm in `taxonomy.md`: personal, project-only, or public — and at which level. The human approves every row.
3. **Publish.** Public principles arrive here only as pull requests the owner merges. Nothing is pushed straight to `main`.

Promotion is earned: a lesson seen once stays at its level, with the broader version written down as a hypothesis until a second context confirms it.

## Three layers

1. **This repo** — universal, domain and tool principles. Public-safe by construction: a denylist check runs in a pre-commit hook and in CI.
2. **Your private layer** — your preferences, voice, bio rules, project registry, raw lessons. Not included; see below.
3. **Project rules** — in each project's own `AGENTS.md`, next to the code.

## Use it

- **Read it:** start with `AGENTS.md`, then browse `principles/INDEX.md`.
- **Run it:** `docs/new-project.md` sets up a machine once and connects each project in five minutes. Start a project from `templates/project-AGENTS.md`. Setup docs cover Claude Code; any harness that reads `AGENTS.md` can load the principles.

### Your private layer

Create your own private repo (e.g. `agent-brain`):

```
AGENTS.md            always loaded: language, reporting format, working preferences (keep it short)
profile/bio.md       facts about you, and what must never be claimed
profile/writing-voice.md
projects/registry.md one row per project: path, what it is, where its canon lives
inbox/               raw lessons written by the `lesson` skill, one file each
lessons/             personal cross-project lessons that are not for the public
denylist.txt         terms that must never reach this repo; read by scripts/check-leaks.sh
```

## Contributing

No personal or project-identifying data, ever. Run `python3 scripts/build_index.py` after adding a principle; CI checks the facets, the index and the denylist.

## License

MIT — see LICENSE.
