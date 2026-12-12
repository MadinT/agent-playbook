#!/usr/bin/env bash
# Usage: check-leaks.sh [files...]   — no args: staged files.
# Denylist lives in the private repo; without it (CI) only generic checks run.
set -u
DENY="${AGENT_BRAIN_DENYLIST:-$HOME/Projects/agent-brain/denylist.txt}"
if [ "$#" -eq 0 ]; then
  set -- $(git diff --cached --name-only --diff-filter=ACM)
fi
[ "$#" -eq 0 ] && exit 0
status=0
if grep -nEH '[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}|/Users/[a-z]|/home/[a-z]' "$@" | grep -v 'example\.com'; then
  echo "leak-check: e-mail or home path found" >&2; status=1
fi
if [ -f "$DENY" ]; then
  terms="$(mktemp)"
  grep -v '^#' "$DENY" | sed '/^[[:space:]]*$/d' > "$terms"
  if [ -s "$terms" ] && grep -nHiF -f "$terms" "$@"; then
    echo "leak-check: denylisted term found" >&2; status=1
  fi
  rm -f "$terms"
else
  echo "leak-check: no denylist at $DENY — generic checks only" >&2
fi
exit $status
