# OSCP+ exam playbook

![Playbook pixel-art banner](../docs/assets/banners/playbook-README.svg)

[← Study guide](../study/README.md) · [Home](../README.md) · [Next: Practice labs →](../labs/README.md)

An offline, evidence-led reference for exam preparation. Read it before exam day and recheck the live [OffSec guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide), proctor instructions, and control panel before an attempt.

**AI rule:** OffSec prohibits AI chatbot use during the exam and reporting phase. Do not use Codex, ChatGPT, or another AI assistant during either phase, and do not send exam content to an AI service.

## Contents

1. [Readiness and time plan](#start-here)
2. [Core workflow](01-workflow.md)
3. [Stage command sheets](stages/README.md)
4. [Command index](04-command-index.md)
5. [Attack notes](attacks/README.md)
6. [Host recipes](recipes/README.md)
7. [Tool library](tools/README.md)
8. [Checklists](03-checklists.md)
9. [Templates](templates/README.md)
10. [Coverage and boundaries](06-coverage.md)
11. [Research decisions](07-decisions.md)
12. [References](../study/03-references.md)
13. [Audit log and future gaps](90-audit-log.md)

## Start here

1. Complete the [system checklist](03-checklists.md#system-readiness) and test the clock, logger, and report workflow in a practice lab.
2. Copy the exam start time and scope from the live control panel. Create one private workspace and six separate host folders:

   ```bash
   export EXAM_LABEL='practice-01'
   bash playbook/scripts/initialize-exam-workspace.sh "$EXAM_LABEL"
   export EXAMDIR="$PWD/work/exams/$EXAM_LABEL"
   ```

3. Start a host session using its explicit private path. For example:

   ```bash
   export HOSTDIR="$EXAMDIR/hosts/$EXAM_LABEL-standalone-1"
   bash playbook/scripts/start-session.sh "$HOSTDIR"
   ```

4. Follow [01-workflow.md](01-workflow.md), then open the stage sheet that matches the observed service or access. Record unsuccessful checks and move on unless new evidence changes the hypothesis.
5. Capture and submit required proof as the current guide directs. Finish the single report, validate it, render the PDF, and package it with the [final checklist](03-checklists.md#proof-report-and-submission).

The workspace and host directories are created under Git-ignored `work/`. Existing paths are never overwritten. Practice target folders outside an exam workspace can be created with `bash playbook/scripts/new-target.sh LABEL`.

## Navigation

- [Workflow](01-workflow.md) — repeatable host and AD sequence, including the stuck-recovery loop.
- [Stage sheets](stages/README.md) — ordered commands and decision points.
- [Attack notes](attacks/README.md) — focused web, credential, encoding, and exploit-research references.
- [Tool library](tools/README.md) — searchable per-tool examples and local manual-page references.
- [Host recipes](recipes/README.md) — one standalone recipe and one AD-chain recipe.
- [Checklists](03-checklists.md) — readiness, work, breaks, proof, report, and submission.
- [Time plan](02-time-plan.md) — configurable checkpoints, not OffSec time rules.
- [Templates](templates/) — blank workspace, host-stage, evidence, and report templates.
- [Coverage map](06-coverage.md) — BOK topics and known gaps.
- [Research decisions](07-decisions.md) — official-rule interpretations and unresolved boundaries.
- [References](../study/03-references.md) — official and maintained technical sources.
- [Audit log](90-audit-log.md) — fixes and future revalidation items.
- [Course-summary index](../docs/summaries/README.md) — condensed notes are public; raw transcripts remain local and Git-ignored.

## Exam rules snapshot

The official pages summarized here were checked **7 December 2026**. The control panel and live guide take precedence.

- Current OSCP+ structure: three standalone hosts and one three-host AD set; 23 hours 45 minutes plus the separate 24-hour report window. The panel gives the actual objectives and point values. Scaled scoring applies to exams starting on or after 1 December 2026 08:00 GMT.
- Required proof must be read from its original location in an interactive shell and entered in the control panel before exam end. Follow the exact live screenshot/context requirement for the target IP.
- Submit one PDF inside an unpassworded `.7z` with the required OSID-based names, size limit, and matching archive MD5.
- The guide prohibits AI chatbots, spoofing, commercial tools, automatic exploitation, mass vulnerability scanners, and actions that perform those functions. Tool availability does not imply permission.
- Metasploit modules and Meterpreter are restricted to one selected target from first use, including checks; they cannot be used to pivot. Handler and `msfvenom` rules are separate.
- AD pivoting may be required. Use routes only to assigned in-scope hosts and review the exact tool feature against current rules.
- Proctor setup and exam start are controlled by the live instructions. Test Linux proctor compatibility in advance and do not screen-record the proctoring session.

OffSec's preparation advice suggests time blocks and light initial scanning; those are recommendations, not exam requirements. See the linked official sources for current details.

## Report preview

From the repository root:

```bash
pandoc --defaults=playbook/templates/pandoc.yaml \
  playbook/templates/08-report-template.md -o /tmp/oscp-report-preview.pdf
```

The template uses local LaTeX fonts and embeds static diagrams for PDF output. The Mermaid source remains readable in Markdown preview. Inspect every PDF render manually before using it.

[← Study guide](../study/README.md) · [Home](../README.md) · [Next: Practice labs →](../labs/README.md)
