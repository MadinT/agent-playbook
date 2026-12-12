# agent-playbook

An agent-neutral playbook of working principles for coding agents, plus skills that run a learning loop: capture lessons during work, distill them into reusable principles.

## Layers

1. **Universal layer (this repo).** Domain-independent principles. Public-safe by construction.
2. **Personal layer (yours, private).** Your own preferences, context and raw lessons. It is not included here. Create your own private repo for it.
3. **Project rules.** Live in each project, next to the code.

## Principle format

Each file in `principles/` follows:

```
# <Title>
**Rule:** … **Why:** … **How to apply:** … **Seen in:** N projects (since YYYY-MM)
```

## Contributing

No personal or project-identifying data, ever. `scripts/check-leaks.sh` enforces this in a pre-commit hook and in CI.

## Setup

See docs/new-project.md.
