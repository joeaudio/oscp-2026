# Target: <authorized lab label>

Keep this host's files together: raw scans in `scans/`, web results in `web/`,
command output in `commands/`, screenshots in `screenshots/`, authorized
artifacts in `loot/`, and the draft finding in `report/`. The
`oscp-scripts/new-target.sh` helper creates these folders.

## Scope and start

- Authorized target and source: <record privately>
- Allowed methods/time window: <record privately>
- Starting access: <account label only; store actual secret outside Git>
- Lab reset/snapshot: <method and timestamp>

## Service map

| Port/protocol | Observation | Evidence path | Next check |
| --- | --- | --- | --- |
| | | | |

## Hypotheses

| Claim | Supporting fact | Disproving check | Status |
| --- | --- | --- | --- |
| | | | untested |

## Timebox log

| Started | Checkpoint | Evidence gained | Next action or reason parked |
| --- | --- | --- | --- |
| | | | |

## Action log

| Time | Exact command/action | Result | Interpretation | Evidence path |
| --- | --- | --- | --- | --- |
| | | | | |

For long output, save the full transcript in `commands/` and record the short
relevant result plus its path here. Record failed checks to avoid repeating
them without new evidence.

## Access and privilege path

Starting identity → observed weakness → new access → privilege change.
Record each transition and an independent verification. Do not paste real
passwords, flags, tokens, VPN addresses or sensitive screenshots into Git.

## Reproduce and clean up

1. Preconditions:
2. Exact steps:
3. Expected evidence:
4. Restoration/cleanup:
5. Remaining uncertainty:

## Report closeout

- [ ] Explain the evidence, exact commands and results in order.
- [ ] Link screenshots beside the steps they prove.
- [ ] Read proof from its original path in an interactive target shell.
- [ ] Show proof contents and the target IP together in the required screenshot.
- [ ] Submit proof through the control panel before the exam ends.
