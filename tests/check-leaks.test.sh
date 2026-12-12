#!/usr/bin/env bash
set -u
here="$(cd "$(dirname "$0")/.." && pwd)"
tmp="$(mktemp -d)"
printf 'Acme Corp\n# comment\n\n' > "$tmp/deny.txt"
printf 'Clean principle text.\n' > "$tmp/clean.md"
printf 'We learned this at acme corp.\n' > "$tmp/deny-hit.md"
printf 'Contact: someone@%s\n' 'gmail.com' > "$tmp/email.md"
printf 'See /%s/someone/x\n' 'Users' > "$tmp/path.md"
fail=0
expect() {
  AGENT_BRAIN_DENYLIST="$tmp/deny.txt" bash "$here/scripts/check-leaks.sh" "$2" >/dev/null 2>&1
  got=$?
  if [ "$got" -ne "$1" ]; then echo "FAIL: $(basename "$2") expected $1 got $got"; fail=1
  else echo "ok: $(basename "$2")"; fi
}
expect 0 "$tmp/clean.md"
expect 1 "$tmp/deny-hit.md"
expect 1 "$tmp/email.md"
expect 1 "$tmp/path.md"
rm -rf "$tmp"
exit $fail
