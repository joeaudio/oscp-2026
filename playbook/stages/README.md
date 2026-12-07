# Stage command sheets

![Stages pixel-art banner](../../docs/assets/banners/playbook-stages-README.svg)

[↑ Exam playbook](../README.md) · [Home](../../README.md) · [Next: Attack notes →](../attacks/README.md)

This is the chooser. Start at stage 1, then follow evidence to the service or host-specific sheet. Do not run every command just because it is listed.

## Contents

1. [Create a private host folder](#create-a-private-host-folder)
2. [Ordered stage sheets](#ordered-stage-sheets)
3. [Placeholder meanings](#placeholder-meanings)

## Create a private host folder

For practice, create one host folder and set its evidence path:

```bash
cd "$HOME/dev/oscp-2026"
export HOST_LABEL='PRACTICE-HOST-LABEL'
bash playbook/scripts/new-target.sh "$HOST_LABEL"
export HOSTDIR="$PWD/work/targets/$HOST_LABEL"
export TARGET='AUTHORIZED_TARGET_IP'
export DOMAIN='CONFIRMED_DOMAIN_IF_RELEVANT'
export DC='CONFIRMED_DC_IP_IF_RELEVANT'
export USER='SUPPLIED_OR_CONFIRMED_USERNAME'
date -Is
bash playbook/scripts/start-session.sh "$HOSTDIR"
```

For an exam workspace, use the exact host path under `work/exams/EXAM-LABEL/hosts/`. Save raw scan output under `01-recon/scans/`, and record the interpretation and next action in that stage's `notes.md`.

## Ordered stage sheets

| Stage | Sheet | Use when |
| --- | --- | --- |
| 1 | [Scope, timestamps, and recon](01-scope-and-recon.md) | Before scanning and at checkpoints |
| 2 | [Service enumeration](02-service-enumeration.md) | A port or service was observed |
| 3 | [Web testing](03-web-enumeration-and-testing.md) | HTTP(S) or a web application is present |
| 4 | [Linux local enumeration](04-linux-enumeration-and-escalation.md) | You have a Linux shell |
| 5 | [Windows local enumeration](05-windows-enumeration-and-escalation.md) | You have a Windows shell |
| 6 | [Active Directory](06-active-directory-and-transitions.md) | An AD set, domain, or credential is in scope |
| 7 | [Credentials](07-credentials-and-wordlists.md) | Evidence supports a username, hash, or candidate |
| 8 | [Evidence and reporting](08-evidence-and-reporting.md) | Throughout the work and at closeout |
| 9 | [Exploit research and validation](09-exploit-research-and-validation.md) | A specific candidate matches observed evidence |

For tool syntax, use the [tool library](../tools/README.md). For a specific web or credential technique, use [attack notes](../attacks/README.md).

## Placeholder meanings

- `$TARGET`: one target IP explicitly assigned or authorized.
- `$TARGET_SUBNET`: a small, explicitly authorized practice-lab CIDR only.
- `$DC`, `$DOMAIN`, `$USER`, `$SHARE`, `$BASE_DN`: values established by evidence or supplied in the control panel.
- `$USERS_FILE`, `$DOMAINS_FILE`, `$WORDLIST`, `$PASSWORD_LIST`: private evidence-derived lab files. A list is not permission to test logins.

Enter passwords at a non-echoing prompt. Do not put secrets in command arguments, shell history, transcripts, Markdown, or screenshots.

[↑ Exam playbook](../README.md) · [Home](../../README.md) · [Next: Attack notes →](../attacks/README.md)
