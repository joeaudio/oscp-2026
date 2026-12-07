#!/usr/bin/env bash
set -euo pipefail

if [[ $# -ne 1 || ! "$1" =~ ^[A-Za-z0-9_-]+$ ]]; then
  echo 'Usage: package-report.sh EXAM-WORKSPACE-LABEL' >&2
  exit 2
fi

repo=$(cd -- "$(dirname -- "$0")/../.." && pwd)
work="$repo/work/exams/$1/10-report"
[[ -d "$work" ]] || { echo "Private report folder not found: $work" >&2; exit 1; }
command -v 7z >/dev/null || { echo '7z is required to make the guide-required archive.' >&2; exit 1; }
read -r -s -p 'OSID (format OS-XXXXX; input hidden): ' osid
printf '\n'
[[ "$osid" =~ ^OS-[A-Za-z0-9]{5}$ ]] || { echo 'OSID format must match OS-XXXXX (five characters after OS-).' >&2; exit 2; }
pdf="$work/OSCP-$osid-Exam-Report.pdf"
archive="$work/OSCP-$osid-Exam-Report.7z"
latest=$(find "$work" -maxdepth 1 -type f -name 'report-*.pdf' -printf '%T@ %p\n' | sort -nr | head -n1 | cut -d' ' -f2-)
[[ -n "$latest" && -s "$latest" ]] || { echo 'Render and review a report-*.pdf first.' >&2; exit 1; }
[[ ! -e "$pdf" ]] || { echo "Refusing to overwrite existing PDF: $pdf" >&2; exit 1; }
[[ ! -e "$archive" ]] || { echo "Refusing to overwrite existing archive: $archive" >&2; exit 1; }
success=0
cleanup() {
  if (( success == 0 )); then
    rm -f -- "$pdf" "$archive"
  fi
}
trap cleanup EXIT
size=$(stat -c %s "$latest")
(( size <= 200000000 )) || { echo 'PDF exceeds the conservative 200 MB limit (200,000,000 bytes).' >&2; exit 1; }
[[ "$(head -c 5 "$latest")" == '%PDF-' ]] || { echo 'Selected report does not have a PDF signature.' >&2; exit 1; }
install -m 600 "$latest" "$pdf"
(cd "$work" && 7z a -t7z "$(basename "$archive")" "$(basename "$pdf")" >/dev/null)
7z t "$archive" >/dev/null
archive_size=$(stat -c %s "$archive")
(( archive_size <= 200000000 )) || { echo 'Archive exceeds the conservative 200 MB limit (200,000,000 bytes).' >&2; exit 1; }
success=1
unset osid
printf 'Archive: %s\nMD5: ' "$archive"
md5sum "$archive"
