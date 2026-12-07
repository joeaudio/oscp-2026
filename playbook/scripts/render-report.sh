#!/usr/bin/env bash
set -euo pipefail

if [[ $# -ne 1 || ! "$1" =~ ^[A-Za-z0-9_-]+$ ]]; then
  echo 'Usage: render-report.sh EXAM-WORKSPACE-LABEL' >&2
  exit 2
fi

repo=$(cd -- "$(dirname -- "$0")/../.." && pwd)
work="$repo/work/exams/$1"
report="$work/10-report/report.md"
[[ -d "$work" ]] || { echo "Private exam workspace not found: $work" >&2; exit 1; }
command -v pandoc >/dev/null || { echo 'pandoc is required; see setup/tools.tsv' >&2; exit 1; }
if [[ ! -f "$report" ]]; then
  install -m 600 "$repo/playbook/templates/08-report-template.md" "$report"
  echo "Created single-exam report draft: $report"
  echo 'Edit this report with all targets, then run this command again to render it.'
  exit 0
fi
python3 "$repo/playbook/scripts/validate-report.py" "$1"

stamp=$(date -u +%Y%m%dT%H%M%SZ)
pdf="$work/10-report/report-$stamp.pdf"
[[ ! -e "$pdf" ]] || { echo "Refusing to overwrite existing render: $pdf" >&2; exit 1; }
source_copy=$(mktemp "$work/10-report/.render-XXXXXX.md")
trap 'rm -f -- "$source_copy"' EXIT
sed 's#../assets/#assets/#g' "$report" > "$source_copy"
cd "$repo"
pandoc --defaults=playbook/templates/pandoc.yaml \
  --resource-path="$work/10-report:$repo:$repo/work:$repo/playbook:$repo/playbook/templates:$repo/playbook/assets" \
  "$source_copy" -o "$pdf"
chmod 600 "$pdf"
printf 'Rendered private PDF: %s\n' "$pdf"
