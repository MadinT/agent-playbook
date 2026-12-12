# agent-playbook

An agent-neutral playbook of working principles for coding agents, plus skills that run a learning loop: capture lessons during work, distill them into reusable principles.

## Layers

1. **Universal layer (this repo).** Domain-independent principles. Public-safe by construction.
2. **Personal layer (yours, private).** Your own preferences, context and raw lessons. It is not included here. Create your own private repo for it.
3. **Project rules.** Live in each project, next to the code.

## Principles

Each file in `principles/` carries facets (stage, scope, trigger, kind) in its frontmatter. The facets, the closed vocabularies in `taxonomy.json` and the sorting algorithm for new lessons live in `taxonomy.md`. `principles/INDEX.md` and the list in `AGENTS.md` are generated: run `python3 scripts/build_index.py`.

## Contributing

No personal or project-identifying data, ever. `scripts/check-leaks.sh` enforces this in a pre-commit hook and in CI.

## Your private layer

Not part of this repo. Create your own private repo (e.g. `agent-brain`) with:

```
AGENTS.md            always loaded: language, reporting format, working preferences (keep it short)
profile/bio.md       facts about you, and what must never be claimed
profile/writing-voice.md
projects/registry.md one row per project: path, what it is, where its canon lives
inbox/               raw lessons written by the `lesson` skill, one file each
lessons/             personal cross-project lessons that are not for the public
denylist.txt         terms that must never reach this repo; read by scripts/check-leaks.sh
```

## Setup

See docs/new-project.md for machine and project setup. Start each project from `templates/project-AGENTS.md`.
