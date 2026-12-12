#!/usr/bin/env bash
BRAIN="${AGENT_BRAIN:-$HOME/Projects/agent-brain}"
PLAYBOOK="${AGENT_PLAYBOOK:-$HOME/Projects/agent-playbook}"
export GIT_TERMINAL_PROMPT=0
for r in "$BRAIN" "$PLAYBOOK"; do
  if [ -d "$r/.git" ]; then git -C "$r" pull --ff-only -q >/dev/null 2>&1 || true; fi
done
n=$(ls "$BRAIN"/inbox/*.md 2>/dev/null | wc -l | tr -d ' ')
echo "Learning loop: when a lesson emerges, capture it with the lesson skill."
if [ "$n" -ge 10 ]; then echo "Inbox holds $n undistilled lessons — offer the user to run the distill skill."; fi
