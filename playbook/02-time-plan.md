# Exam clock and target timeboxes

The current proctored OSCP duration is 23 hours 45 minutes. Confirm the scheduled time and all requirements in the current control panel. This is a suggested wall-clock plan, not an OffSec allocation. OffSec suggests 2–3 hours per standalone, 4 hours for the AD set, and up to 2 hours for privilege escalation after a shell. The plan below uses the upper end of each standalone block; use the flexible block for additional escalation, rest, and revisits. Follow the control panel's objectives and point values.

## Suggested schedule

| Elapsed | Block | Checkpoint |
| --- | --- | --- |
| 00:00–00:30 | Proctor, scope, folders, clock, log | All targets listed and each folder created |
| 00:30–01:15 | First-pass recon/triage across assigned targets | Open ports, incomplete scans, clearest lead per host |
| 01:15–04:15 | Standalone 1 | At 02:45, note a lead or park it; 04:15 switch/checkpoint |
| 04:15–07:15 | Standalone 2 | At 05:45, note a lead or park it; 07:15 switch/checkpoint |
| 07:15–10:15 | Standalone 3 | At 08:45, note a lead or park it; 10:15 switch/checkpoint |
| 10:15–14:15 | AD chain | Use OffSec's 4-hour suggestion; note each host transition |
| 14:15–19:45 | Flexible work, meals, rest, sleep | Revisit only with new evidence; use objectives/points to choose |
| 19:45–23:45 | Proof, screenshots, report, submission | Enter proofs before end; final check before 23:45 |

Use light initial scans, then manually inspect discovered services while longer scans run. Avoid heavy scans on multiple targets at once. The 5.5-hour flex block is shared by food, breaks, sleep, extra privilege escalation, and revisiting a host with a new lead; it is not 5.5 hours of additional hacking. Move a block when the control panel, proctor, or evidence requires it. Preserve the final four hours for proofs and closeout.

## Target board

Fill one row per assigned host from the live control panel.

| Target | IP/label | Start | Checkpoint | Status | Current evidence | Next action |
| --- | --- | --- | --- | --- | --- | --- |
| Standalone 1 |  |  |  | Untested |  |  |
| Standalone 2 |  |  |  | Untested |  |  |
| Standalone 3 |  |  |  | Untested |  |  |
| AD host 1 |  |  |  | Untested |  |  |
| AD host 2 |  |  |  | Untested |  |  |
| AD host 3 |  |  |  | Untested |  |  |

The actual target count and objectives come from your exam control panel. Remove rows that do not apply and add any target the control panel specifies.

## Alarms

The clock reads `config.example.json` by default. For custom checkpoints, copy it to ignored `config.local.json`, edit labels and offsets, then run:

```bash
# Practice only: begin a local timer at the current time.
python3 playbook/scripts/exam_clock.py --start-now
# Exam: enter the exact scheduled start from the reminder email with its UTC offset.
python3 playbook/scripts/exam_clock.py --start 2026-12-07T09:00:00+11:00 --show
```

For the exam, use the scheduled start time, not the time the VPN finishes connecting: the exam duration runs from the scheduled time regardless of onboarding duration. Use an explicit UTC offset. `--start-now` is for practice only. The timer announces checkpoints in the terminal and uses `notify-send` when available. It stops at the configured duration. Check the calculated hard end against OffSec's schedule; do not rely on a timer as the only clock.

Each clock row shows local clock time, elapsed time, time remaining, target, status (`Review` means update it from the target board), and the next action. The target board remains the source of the live target status.

Each host checkpoint should say one of: `continue: new evidence`, `park: no new lead`, `switch: stronger lead elsewhere`, or `proof/report: stop new exploitation`. Record the decision in the host notes.
