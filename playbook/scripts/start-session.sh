#!/usr/bin/env bash
set -euo pipefail

if [[ $# -ne 1 ]]; then
  echo 'Usage: start-session.sh PRIVATE-HOST-DIRECTORY' >&2
  echo 'Use work/targets/LABEL for practice or work/exams/LABEL/hosts/HOST for an exam.' >&2
  exit 2
fi
repo=$(cd -- "$(dirname -- "$0")/../.." && pwd)
work_root=$(realpath -m "$repo/work")
input=$1
[[ -d "$input" ]] || { echo "Host directory not found: $input" >&2; exit 1; }
host=$(realpath "$input")
case "$host/" in "$work_root/"*) ;; *) echo 'Host directory must be under private work/.' >&2; exit 2 ;; esac
[[ -d "$host/00-scope/logs" ]] || { echo 'Missing 00-scope/logs; create the host workspace first.' >&2; exit 1; }
stamp=$(date -u +%Y%m%dT%H%M%SZ)
log="$host/00-scope/logs/session-$stamp.log"
timing="$host/00-scope/logs/session-$stamp.timing"
printf 'Output log: %s\nTiming log: %s\nStop safely with Ctrl-D or type exit.\n' "$log" "$timing"
printf 'No separate input log is created. The terminal may echo commands into output; avoid secrets in command arguments.\n'
exec script --quiet --flush --log-out "$log" --log-timing "$timing"
