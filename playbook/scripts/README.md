# Playbook helpers

![Scripts pixel-art banner](../../docs/assets/banners/playbook-scripts-README.svg)

[↑ Exam playbook](../README.md) · [Home](../../README.md) · [Next: Practice-lab helpers →](practice-only/README.md)

The scripts organize local notes and report evidence. They do not make exploit decisions. Read the script and check the live OffSec guide before using any helper during an exam.

## Contents

- [Core workflow helpers](#core-workflow-helpers)
- [Practice-only helpers](#practice-only-helpers)
- [Tests](#tests)

## Core workflow helpers

| Script | Purpose | Boundary |
| --- | --- | --- |
| [`exam_clock.py`](exam_clock.py) | Schedule local checkpoints | Planning aid; use the scheduled start and timezone from the control panel |
| [`initialize-exam-workspace.sh`](initialize-exam-workspace.sh) | Create one private exam overview, report, evidence index, and six host folders | Local note setup; never overwrites an existing workspace |
| [`new-target.sh`](new-target.sh) | Create a private practice host folder | Defaults to `work/targets/`; optional base must remain under private `work/` |
| [`recon-one.sh`](recon-one.sh) | Initial top-1,000 service scan, optional full TCP scan, and service checks for new ports | Confirmation required; one RFC1918 IPv4 target; no vulnerability scan |
| [`start-session.sh`](start-session.sh) | Start timestamped terminal output and timing logs | Output-only logging; command arguments may appear in transcript output |
| [`render-report.sh`](render-report.sh) | Validate and render the single exam report | Review the resulting PDF against private evidence |
| [`validate-report.py`](validate-report.py) | Check sections, prompts, and local image paths | Cannot assess image content or report truth |
| [`package-report.sh`](package-report.sh) | Name, archive, size-check, and hash one reviewed PDF | OSID prompt is hidden; run from an unlogged terminal |
| [`check-tooling.sh`](check-tooling.sh) | Check selected tool presence and cached package versions | Read-only; presence does not imply exam permission |
| [`export-manpages.sh`](export-manpages.sh) | Export installed local man pages beside tool notes | Offline; outputs are private and Git-ignored |

## Practice-only helpers

| Script | Purpose | Boundary |
| --- | --- | --- |
| [`recon-subnet-lab.sh`](practice-only/recon-subnet-lab.sh) | Small RFC1918 lab host discovery | Practice lab only |
| [`recheck-smb-known-credential.sh`](practice-only/recheck-smb-known-credential.sh) | Check one known SMB credential against a short explicit lab list | Practice lab only; no guessing or credential lists |
| [`make-wordlist.py`](practice-only/make-wordlist.py) | Build a capped offline candidate list from private notes | Practice lab only; no login/hash testing |

## Tests

Run the complete suite through one entry point:

```bash
bash setup/verify.sh
```

The tests are under `tests/`. The report workflow test uses synthetic content, a fake OSID, and private temporary workspaces; it performs no network or target activity.

Target evidence, credentials, logs, screenshots, and completed reports belong under ignored `work/`. Never stage that data.

[↑ Exam playbook](../README.md) · [Home](../../README.md) · [Next: Practice-lab helpers →](practice-only/README.md)
