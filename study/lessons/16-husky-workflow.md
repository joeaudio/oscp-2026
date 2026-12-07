# Host workflow and report organization

Use the same evidence-led loop for each assigned host:

**scope → recon → service enumeration → hypothesis → validation → access → local enumeration → escalation or AD transition → proof → report.**

The stage sheets and scripts in the [playbook](../../playbook/README.md) are the maintained reference. Community workflows such as [Husky's OSCP workflow](https://github.com/TheHuskyHacker/OSCPv.2/blob/7af76a68c2655c5b3c4c3b25e4d0035970fbbcae/OSCP_WORKFLOW.md) can help with study habits, but they are not exam authority. Verify every exam rule and tool feature against the current [OffSec guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide) and control panel.

## Create the private workspace

The workspace initializer creates an overview, report scaffold, evidence index, and six host folders. The folders are local data under ignored `work/`; they are not part of the public repository.

```bash
export EXAM_LABEL='practice-01'
bash playbook/scripts/initialize-exam-workspace.sh "$EXAM_LABEL"
export EXAMDIR="$PWD/work/exams/$EXAM_LABEL"
```

Each host has the same ordered stages:

```text
00-scope/
01-recon/
02-enumeration/
03-hypotheses/
04-validation/
05-access/
06-local-enumeration/
07-privilege-escalation/
08-lateral-movement/
09-proof/
10-report/
```

Set `HOSTDIR` to the assigned host before using a session or collection script. For example:

```bash
export HOSTDIR="$EXAMDIR/hosts/$EXAM_LABEL-standalone-1"
bash playbook/scripts/start-session.sh "$HOSTDIR"
```

The logger writes a timestamped transcript and timing record in that private host folder. It captures terminal output, not a separate typed-input log. Tool output can still contain secrets, so keep the workspace private and do not paste credentials into commands. Save structured scan output and focused evidence under the matching stage. Use the normal screenshot method and the live proctor instructions; do not automate screen capture.

## Work one evidence-backed path at a time

1. Confirm that the host address is assigned and in scope. Record the source and start time in `00-scope/notes.md`.
2. Identify reachable services with a bounded scan. Save raw output under `01-recon/scans/`; record open ports, service clues, and the next check.
3. Enumerate only observed services. Record the exact command, result, and evidence file under `02-enumeration/`.
4. Write a testable hypothesis in `03-hypotheses/`. State which observation supports it and what result would disprove it.
5. Validate one hypothesis at a time. Save the request, response, or command output in `04-validation/`. Use `Untested`, `Tried / no result`, `Confirmed`, or `Blocked`; after a failed check, move on unless new evidence changes the hypothesis.
6. After access, record the shell type, identity, host, and time. Re-enumerate locally before selecting a privilege escalation path. For AD, record each credential's source and the in-scope service/host where it was tested; never infer that it works elsewhere.
7. Capture required proof from its original location exactly as the current guide specifies. Preserve the required target context and record the screenshot filename and submission status in the evidence index.
8. Write the report from the saved evidence while the sequence is fresh: starting context → observation → test → result → impact/proof.

## Timebox and recover when stuck

Use the configurable [time plan](../../playbook/02-time-plan.md), based on the actual exam start time and remaining time shown by OffSec. A practical loop is to set a short block, state the next test before starting it, and review the result when the block ends. Take planned breaks and reserve time for proof, report rendering, and final review. These are workflow recommendations, not OffSec time allocations.

If stuck, stop repeating the same check. Update the host notes with:

- What is confirmed, with the evidence path.
- What was tried and the observed result.
- The assumption that failed or remains untested.
- One new evidence-based test, or the condition for parking this host.

Then switch to another assigned objective and return when new evidence or a fresh hypothesis is available. Do not expand scope to make progress.

## External references and scripts

The `external/` directory is local-only and Git-ignored. Its contents are third-party source checkouts, not maintained playbook components. They are not installed, invoked, or recommended by the standard workflow. If using a third-party script in an authorized practice lab, inspect the exact source, scope, probes, output paths, and dependencies first; run it against one explicit target and verify its findings manually. Do not assume a script is allowed because it is installed or because a community checklist recommends it. The exam guide and control panel take precedence.

For supported local scripts and their examples, use [playbook/scripts/README.md](../../playbook/scripts/README.md). For the ordered commands and decision points, use the [stage sheets](../../playbook/stages/README.md). The public report outline and private exam-report scaffold are linked from the [playbook quick start](../../playbook/README.md).

## Sources

- TheHuskyHacker, [OSCPv.2 workflow](https://github.com/TheHuskyHacker/OSCPv.2/blob/7af76a68c2655c5b3c4c3b25e4d0035970fbbcae/OSCP_WORKFLOW.md), community study reference; checked 2026-12-06. Old exam details and automation advice require independent verification.
- OffSec, [OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide), authoritative exam reference; checked 2026-12-06. The live guide and panel supersede this note.
