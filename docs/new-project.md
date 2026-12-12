# New project and new machine setup

## 1. One-time setup per machine

1. Clone both repos into `~/Projects/`:
   - `agent-playbook` from GitHub.
   - `agent-brain`: your own private repo for the personal layer. Create it from the structure described in README if you don't have one.

   ```bash
   mkdir -p ~/Projects && cd ~/Projects
   gh repo clone <owner>/agent-playbook
   gh repo clone <you>/agent-brain
   ```

2. Enable the leak-check pre-commit hook. It is per-clone; without it nothing blocks a leak locally (CI still runs the generic checks).

   ```bash
   git -C ~/Projects/agent-playbook config core.hooksPath .githooks
   ```

3. Create `~/.claude/CLAUDE.md` with these two lines:

   ```
   @~/Projects/agent-brain/AGENTS.md
   @~/Projects/agent-playbook/AGENTS.md
   ```

4. Symlink the skills:

   ```bash
   mkdir -p ~/.claude/skills
   ln -s ~/Projects/agent-playbook/skills/lesson ~/.claude/skills/lesson
   ln -s ~/Projects/agent-playbook/skills/distill ~/.claude/skills/distill
   ```

5. Add the SessionStart hook to `~/.claude/settings.json`. Merge it into the existing file; don't overwrite.

   ```json
   {"hooks":{"SessionStart":[{"hooks":[{"type":"command","command":"bash ~/Projects/agent-playbook/hooks/session-start.sh 2>/dev/null || true"}]}]}}
   ```

6. Other harnesses: point them at the same two AGENTS.md files (for example a global AGENTS.md symlink where the harness supports one).

## 2. Per project

1. Copy `templates/project-AGENTS.md` to the project root as `AGENTS.md` and fill it in.
2. Make `CLAUDE.md` contain just `@AGENTS.md`.
3. Add a row to the project registry in your private repo.

This works for non-software projects too (channels, an offline business): the Stack section lists tools or channels instead of frameworks.

## 3. Smoke test

Open a fresh session in the project and ask: "who am I, how do we work, which lesson skills exist?" It must answer without you retelling anything.

Then deliberately correct the agent on something and check that a file lands in the private inbox.

## 4. Troubleshooting

- **Imports not loading:** run `/memory` and check that both AGENTS.md files are listed. Check the paths in `~/.claude/CLAUDE.md`.
- **Hook not firing:** open `/hooks` and check the SessionStart entry; run the command by hand to see errors (the hook silences them).
- **Skills missing:** check the symlinks with `ls -l ~/.claude/skills` and that they point at existing directories.
