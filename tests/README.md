# Offline tests

![Tests pixel-art banner](../docs/assets/banners/tests-README.svg)

[← Setup](../setup/README.md) · [Home](../README.md)

## Contents

- [Run the full verification](#run-the-full-verification)
- [Run the public-content guard](#run-the-public-content-guard)
- [Run the study-plan checks](#run-the-study-plan-checks)
- [Test coverage](#test-coverage)

## Run the full verification

Run every repository test and the report-workspace integration check with one command:

```bash
bash setup/verify.sh
```

Python tests are grouped here. The integration test creates a synthetic exam workspace under ignored `work/`, renders and packages a fake report, verifies the archive contents, and removes its artifacts on exit. It makes no network connections and scans no targets.

## Run the study-plan checks

Run the focused tests for the 90-day tracker and quiz structure:

```bash
python3 -m unittest tests.test_study_progress tests.test_study_quiz -v
```

These tests verify 90 calendar entries, five questions and explained answers per day, daily links, private response checkboxes, score/status recording, and progress reporting.

## Run the public-content guard

The public-content guard is also available directly:

```bash
python3 tests/public_content/check_public.py
```

It reviews staged, modified, and untracked non-ignored files. Review the Git diff and file status yourself as well; automated checks cannot identify every private detail.

## Test coverage

Python unit tests cover the exam clock, report validation, wordlist helper, public-content guard, loopback web lab, the 90-day study tracker, and the five-question daily quiz and answer links. The shell integration check creates a disposable private workspace, renders a synthetic report, and validates its archive.

[← Setup](../setup/README.md) · [Home](../README.md)
