#!/usr/bin/env bash
set -euo pipefail

if [[ $# -ne 1 || ! "$1" =~ ^[A-Za-z0-9_-]+$ ]]; then
  echo 'Usage: initialize-exam-workspace.sh EXAM-LABEL' >&2
  exit 2
fi
repo=$(cd -- "$(dirname -- "$0")/../.." && pwd)
exam="$repo/work/exams/$1"
labels=(
  "$1-standalone-1" "$1-standalone-2" "$1-standalone-3"
  "$1-ad-host-1" "$1-ad-host-2" "$1-ad-host-3"
)
if [[ -e "$exam" ]]; then
  echo "Exam folder already exists; nothing created: $exam" >&2
  exit 1
fi
umask 077
mkdir -p "$exam/00-scope" "$exam/10-report" "$exam/hosts"
created=()
cleanup() {
  status=$?
  if (( status != 0 )); then
    for target in "${created[@]}"; do rm -rf -- "$target"; done
    rm -rf -- "$exam"
  fi
}
trap cleanup EXIT
cp "$repo/playbook/templates/01-exam-overview.md" "$exam/00-scope/exam-overview.md"
cp "$repo/playbook/templates/08-report-template.md" "$exam/10-report/report.md"
cp "$repo/playbook/templates/evidence-index.csv" "$exam/10-report/evidence-index.csv"
for label in "${labels[@]}"; do
  target=$(bash "$repo/playbook/scripts/new-target.sh" "$label" "$exam/hosts")
  created+=("$target")
done
trap - EXIT
printf 'Exam overview: %s/00-scope/exam-overview.md\nFinal report draft: %s/10-report/report.md\n' "$exam" "$exam"
printf 'Host workspaces: %s/hosts/\n' "$exam"
