#!/usr/bin/env bash
set -u

ROOT="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"
failures=0
pass() { printf 'PASS  %s\n' "$*"; }
fail() { printf 'FAIL  %s\n' "$*"; failures=$((failures + 1)); }

bash playbook/scripts/check-tooling.sh && pass 'selected core tool versions match the local APT cache' \
  || fail 'one or more core tools are missing or behind the local APT cache'
python3 -m unittest discover -s tests -t . -p 'test_*.py' \
  && pass 'offline unit tests' || fail 'offline unit tests'
python3 tests/public_content/check_public.py \
  && pass 'public-content scan' || fail 'public-content scan'
bash tests/test_workflow.sh \
  && pass 'private workspace, report, and archive workflow' || fail 'report workflow'

tmp_pdf="$(mktemp --suffix=.pdf)"
trap 'rm -f "$tmp_pdf"' EXIT
if pandoc --pdf-engine-opt=-interaction=nonstopmode \
    --pdf-engine-opt=-halt-on-error labs/templates/01-finding-report.md -o "$tmp_pdf" \
    && [[ -s "$tmp_pdf" ]] && [[ "$(head -c 5 "$tmp_pdf")" == '%PDF-' ]]; then
  pass 'Pandoc produced a PDF with the default engine'
else
  fail 'Pandoc PDF conversion'
fi

if (( failures == 0 )); then
  echo 'LOCAL SETUP VERIFIED'
  exit 0
fi
printf 'LOCAL SETUP NEEDS ATTENTION: %d check(s) failed. Review output above.\n' "$failures"
exit 1
