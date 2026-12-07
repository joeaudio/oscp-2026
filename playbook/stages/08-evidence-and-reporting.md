# 8. Timestamps, evidence, and reporting

The report should let another tester reproduce the path from observation to proof. Capture the command, relevant output, timestamp, interpretation, and next action as you work. Use the private host folders; never add real exam data to Git.

## Start a host session

```bash
export HOSTDIR='/path/to/private/work/targets/HOST-LABEL'
date -Is | tee -a "$HOSTDIR/00-scope/timing.log"
playbook/scripts/start-session.sh HOST-LABEL
```

The logger stores a timestamped terminal transcript in the chosen private folder. It does not record typed input. Do not type passwords, tokens, or proof values into a transcript. Stop with `exit` or Ctrl-D and verify the log path printed at startup.

For each action, append to the stage `notes.md`: time, exact command, output file, observation, meaning, status (`Untested`, `Tried / no result`, `Confirmed`, `Blocked`), and next check. Keep full raw output where useful, but summarize the relevant lines in the report.

## Evidence screenshots

Use the normal desktop screenshot method and follow the proctor’s current instructions. Do not record video. Use screenshots only when they prove a required state or materially clarify an attack step. Preserve the full required context and do not fabricate, alter, or crop away required information.

For required proof, show the proof value from its original path in an interactive shell and include the target IP as required by the current guide. Use the platform’s normal screenshot tool and save the unaltered file under:

```text
$HOSTDIR/09-proof/screenshots/
```

The output-only `script` logger records command output, so it will record a proof value printed in that terminal. Keep proof screenshots and values out of general transcripts: stop that logger first and use a separate interactive terminal for the required proof display, or use a separate shell that is not being logged. Do not terminate a needed remote shell until you have a safe way to reconnect. Keep the required screenshot private.

Use the exact proof path shown in the live panel. The current guide's examples place Linux `proof.txt` under `/root/` and Windows `proof.txt` on the Administrator Desktop; `local.txt` is available to an unprivileged account. Do not assume those example paths override the panel. In the same interactive shell, run the proof display and IP command before taking one screenshot:

```bash
# Set this to the exact path from the control panel before starting the shell.
export PROOF_PATH='/root/proof.txt'
# Linux: display the proof and then target IP context in the same shell.
cat "$PROOF_PATH"
ip addr
```

```cmd
# Set this to the exact path from the control panel before starting the shell.
set "PROOF_PATH=C:\Users\Administrator\Desktop\proof.txt"
REM Windows: display the proof and then target IP context in the same shell.
type "%PROOF_PATH%"
ipconfig
```

Name files consistently, for example `20261207T101500Z-host-proof.png`; add the timestamp, path, command/context, and what it establishes to `work/exams/EXAM-LABEL/10-report/evidence-index.csv`. Ask the proctor before taking optional periodic screenshots beyond required proof.

In the master report, embed each screenshot with a relative path from `work/exams/EXAM-LABEL/10-report/report.md`, for example:

```markdown
`![Host proof shown with target IP](../hosts/HOST-LABEL/09-proof/screenshots/20261207T101500Z-host-proof.png)`
```

Replace the label and filename with the actual private evidence path. Pandoc resolves this relative path when rendering; check that the image appears in the PDF.

## Build and review the report

Use the single private exam report at `work/exams/EXAM-LABEL/10-report/report.md`. The initializer creates it from `templates/08-report-template.md`; keep per-host evidence and stage notes in each host folder, then write all host narratives and AD transitions into this one report. Do not submit six separate host PDFs. Do not include secrets or unrelated scan dumps.

```bash
playbook/scripts/render-report.sh EXAM-LABEL
```

Before packaging, verify every finding’s reproduction steps, original exploit URL, code changes and rationale if applicable, proof screenshot, and target context. Compare each claim to the private raw evidence.

```bash
playbook/scripts/package-report.sh EXAM-LABEL
```

The package helper requests the OSID without echo, but prints the OSID-based archive path afterward. Stop the general transcript and run this helper in a private unlogged terminal so the identifier is not written into a session log. It creates the guide-required names/archive locally. Check the current guide and portal for the exact filename, size, upload window, and submission result. Never commit generated PDFs, archives, screenshots, logs, target data, credentials, or OSID.

After objectives and reporting, remove downloaded applications/files/source code when the current guide requires it. Preserve report evidence first. Do not change target machine state as a generic cleanup task; follow the control panel and proctor instructions. See the [cleanup checklist](../03-checklists.md#cleanup-after-objectives-and-report-capture).
