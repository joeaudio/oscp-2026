# Standalone host recipe

This is one reusable sequence for any standalone slot. It makes no assumption about the target OS, port list, or vulnerable service.

## 0. Select the slot and start private logging

Create the exam-style workspace once from the [recipe index](README.md). Set `HOST_SLOT` to 1, 2, or 3 and copy the target IP from the control panel.

```bash
cd "$HOME/dev/oscp-2026"
export EXAM_LABEL='practice-01'
export HOST_SLOT=1
export HOST_LABEL="$EXAM_LABEL-standalone-$HOST_SLOT"
export EXAMDIR="$PWD/work/exams/$EXAM_LABEL"
export HOSTDIR="$EXAMDIR/hosts/$HOST_LABEL"
export TARGET='ASSIGNED_OR_AUTHORIZED_TARGET_IP'
date -Is
bash playbook/scripts/start-session.sh "$HOSTDIR"
```

Record the target source, objective, start time, and next checkpoint in `$HOSTDIR/00-scope/notes.md`.

## 1. Recon and port inventory

```bash
nmap -v -sC -sV -T3 --reason \
  -oA "$HOSTDIR/01-recon/scans/initial" "$TARGET"
```

This checks Nmap's default top 1,000 TCP ports. `-sV` identifies service/version details and `-sC` runs default scripts on discovered ports. Extract a reusable list of open port numbers from the saved output:

```bash
export PORTS="$(awk '$1 ~ /^[0-9]+\/tcp$/ && $2 == "open" { sub(/\/tcp$/, "", $1); print $1 }' \
  "$HOSTDIR/01-recon/scans/initial.nmap" | paste -sd, -)"
printf 'Open TCP ports: %s\n' "${PORTS:-none found}"
```

Follow the [scope and recon stage](../stages/01-scope-and-recon.md) for a full TCP scan and service mapping. It explains when to run a follow-up check on newly discovered ports; do not repeat `-sC -sV` on ports already covered by the initial scan.

## 2. Enumerate observed services

Use the [service sheet](../stages/02-service-enumeration.md) for each open service. If HTTP(S) is present, follow the [web stage](../stages/03-web-enumeration-and-testing.md), [web workflow](../attacks/web/01-web-test-workflow.md), and [Burp setup](../tools/web/burp-community/01-tool-notes.md). If SMB is present, begin with a one-host share query. If FTP is present, test anonymous access only when offered. Save output under `$HOSTDIR/02-enumeration/<service>/`; write the interpretation and next check in that stage's `notes.md`.

## 3. Validate one exploit hypothesis

```bash
searchsploit 'OBSERVED PRODUCT VERSION'
# Inspect a candidate only after matching its product/version and prerequisites.
searchsploit -x EDB-ID
file ./candidate
sha256sum ./candidate
```

Read the source, compare prerequisites and architecture, then validate the smallest relevant behavior in scope. Follow [exploit research and validation](../stages/09-exploit-research-and-validation.md).

## 4. Verify access and enumerate locally

After access, independently verify host and account. Continue with the matching [Linux](../stages/04-linux-enumeration-and-escalation.md) or [Windows](../stages/05-windows-enumeration-and-escalation.md) stage sheet. Check one evidence-backed lead at a time and record unsuccessful checks.

## 5. Proof and report

Follow [evidence and reporting](../stages/08-evidence-and-reporting.md). Capture required proof from its original path with the target context required by the live guide. Record submission status and add a factual narrative to the single report at `$EXAMDIR/10-report/report.md`. Park this host at a checkpoint if a lead stalls without new evidence.
