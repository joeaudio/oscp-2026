#!/usr/bin/env bash
set -euo pipefail

repo=$(cd -- "$(dirname -- "$0")/.." && pwd)
label="playbook-test-$$"
exam="$repo/work/exams/$label"
targets=(
  "$exam/hosts/$label-standalone-1"
  "$exam/hosts/$label-standalone-2"
  "$exam/hosts/$label-standalone-3"
  "$exam/hosts/$label-ad-host-1"
  "$exam/hosts/$label-ad-host-2"
  "$exam/hosts/$label-ad-host-3"
)
for path in "$exam" "${targets[@]}"; do
  [[ ! -e "$path" ]] || { echo "Refusing to touch existing test path: $path" >&2; exit 1; }
done
cleanup() {
  rm -rf -- "$exam"
}
trap cleanup EXIT

command -v pandoc >/dev/null
command -v pdflatex >/dev/null
command -v 7z >/dev/null
git -C "$repo" check-ignore -q 'docs/summaries/000 - Example Summary.md'
! git -C "$repo" check-ignore -q docs/summaries/README.md
bash "$repo/playbook/scripts/initialize-exam-workspace.sh" "$label" >/dev/null
[[ -s "$exam/00-scope/exam-overview.md" ]]
[[ -s "$exam/10-report/report.md" ]]
[[ -s "$exam/10-report/evidence-index.csv" ]]
for target in "${targets[@]}"; do [[ -s "$target/01-recon/notes.md" ]]; done
cp "$repo/playbook/assets/proof-placeholder.png" \
  "${targets[0]}/09-proof/screenshots/test-proof.png"

cat > "$exam/10-report/report.md" <<EOF
---
title: "Offline workflow test report"
author: "Test"
date: "2026-12-07"
---

# Assessment details
Offline script test.

# Executive summary
No target activity was performed.

# Scope and approach
No target was in scope.

# Methodology
Local report-render workflow only.

# Host findings
No host findings.

![Workflow diagram](workflow.png)
![Host proof shown with target IP](../hosts/$label-standalone-1/09-proof/screenshots/test-proof.png)

# Proof
No proof collected.

# Closeout and limitations
This is a disposable local test artifact.
EOF

render_output=$(bash "$repo/playbook/scripts/render-report.sh" "$label" 2>&1) || {
  printf '%s\n' "$render_output" >&2
  exit 1
}
if grep -Fq 'Could not fetch resource' <<< "$render_output"; then
  printf '%s\n' "$render_output" >&2
  echo 'FAIL  report image resource could not be rendered' >&2
  exit 1
fi
latest=$(find "$exam/10-report" -maxdepth 1 -type f -name 'report-*.pdf' -print -quit)
[[ -s "$latest" && "$(head -c 5 "$latest")" == '%PDF-' ]]
printf 'OS-00000\n' | bash "$repo/playbook/scripts/package-report.sh" "$label" >/dev/null
[[ -s "$exam/10-report/OSCP-OS-00000-Exam-Report.pdf" ]]
[[ -s "$exam/10-report/OSCP-OS-00000-Exam-Report.7z" ]]
7z t "$exam/10-report/OSCP-OS-00000-Exam-Report.7z" >/dev/null
7z l -slt "$exam/10-report/OSCP-OS-00000-Exam-Report.7z" | grep -Fq 'Path = OSCP-OS-00000-Exam-Report.pdf'

printf 'PASS  private exam workspace, six host folders, PDF render, and single-PDF archive\n'
