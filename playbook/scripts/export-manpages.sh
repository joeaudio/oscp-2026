#!/usr/bin/env bash
set -euo pipefail

repo=$(cd -- "$(dirname -- "$0")/../.." && pwd)
root="$repo/playbook/tools"
command -v man >/dev/null || { echo 'man-db is not installed; no manual pages exported.' >&2; exit 1; }

count=0
missing=0
while IFS= read -r -d '' notes; do
  page=$(sed -n 's/^MANPAGE: //p' "$notes" | head -n1)
  [[ -n "$page" && "$page" != NONE ]] || continue
  folder=${notes%/01-tool-notes.md}
  if man -w "$page" >/dev/null 2>&1; then
    MANWIDTH=100 man -P cat "$page" > "$folder/MANPAGE.local.txt"
    chmod 600 "$folder/MANPAGE.local.txt"
    printf 'Exported local man page: %s (%s)\n' "$folder/MANPAGE.local.txt" "$page"
    ((count += 1))
  else
    printf 'No installed man page: %s (use the help/source link in 01-tool-notes.md)\n' "$page"
    ((missing += 1))
  fi
done < <(find "$root" -type f -name 01-tool-notes.md -print0 | sort -z)
printf 'Manual pages exported: %d; unavailable locally: %d. Snapshots are Git-ignored.\n' "$count" "$missing"
