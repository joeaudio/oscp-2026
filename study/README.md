# Study guide

![Study pixel-art banner](../docs/assets/banners/study-README.svg)

[Home](../README.md) · [Next: Exam playbook →](../playbook/README.md)

## Contents

- [Recommended path](#recommended-path)
- [Lessons in learning order](#lessons-in-learning-order)
- [Practice and progress](#practice-and-progress)
- [Course topic map](02-course-map.md)
- [References](03-references.md)

## Recommended path

1. Follow the [90-day study plan](01-study-plan.md) to schedule course reading and lab practice.
2. Open the [daily calendar](04-90-day-calendar.md) and complete the day’s objective and command drill.
3. Read the matching lesson below, then finish the related course exercise before using a walkthrough.
4. Answer the [five-question daily quiz](05-daily-quiz.md), then review the [explained answers](06-quiz-answers.md).
5. Track your work with the [progress commands](04-90-day-calendar.md#progress-commands). Private progress data stays under Git-ignored `work/`.

Need a quick command reference? Open the [PEN-200 master command sheet](../docs/summaries/149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md). The live OffSec course, exam guide, and control panel remain authoritative.

## Lessons in learning order

| Lesson | Main practice | Playbook reference |
| --- | --- | --- |
| [01 Workflow](lessons/01-workflow.md) | Scope, evidence, report-ready reasoning | [Workflow](../playbook/01-workflow.md) |
| [02 Enumeration](lessons/02-enumeration.md) | Ports, banners, DNS/SMB/HTTP follow-up | [Recon and services](../playbook/stages/01-scope-and-recon.md) |
| [03 Web method](lessons/03-web-method.md) | Requests, sessions, client-side boundaries | [Web stage](../playbook/stages/03-web-enumeration-and-testing.md) |
| [04 Web attacks](lessons/04-web-attacks.md) | Traversal, uploads, command injection | [Web attack notes](../playbook/attacks/web/01-web-test-workflow.md) |
| [05 SQL injection](lessons/05-sqli.md) | Manual true/false proof and parameterization | [SQL injection](../playbook/attacks/web/02-sql-injection.md) |
| [06 Exploit triage](lessons/06-exploit-triage.md) | Public PoC review and repair | [Exploit research](../playbook/attacks/04-exploit-research.md) |
| [07 Passwords](lessons/07-passwords.md) | Online vs offline checks, hash types | [Credentials stage](../playbook/stages/07-credentials-and-wordlists.md) |
| [08 Linux](lessons/08-linux-privesc.md) | Manual privilege enumeration | [Linux stage](../playbook/stages/04-linux-enumeration-and-escalation.md) |
| [09 Windows](lessons/09-windows-privesc.md) | Service, task, and token checks | [Windows stage](../playbook/stages/05-windows-enumeration-and-escalation.md) |
| [10 Active Directory](lessons/10-ad.md) | Domain paths and authentication conditions | [AD stage](../playbook/stages/06-active-directory-and-transitions.md) |
| [11 Pivoting](lessons/11-pivoting.md) | SSH forwarding and route diagrams | [Tunnel notes](../playbook/attacks/02-shells-and-transfers.md) |
| [12 Exam practice](lessons/12-exam-practice.md) | Timed attempts, policy, and reporting | [Checklists](../playbook/03-checklists.md) |
| [13 Scanning](lessons/13-scanning.md) | Validation and scanner limits | [Recon stage](../playbook/stages/01-scope-and-recon.md) |
| [14 Client-side and AV](lessons/14-client-av.md) | Client actions and defensive boundaries | [Coverage limits](../playbook/06-coverage.md) |
| [15 Metasploit](lessons/15-metasploit.md) | Framework anatomy and exam restrictions | [Tool index](../playbook/tools/README.md) |
| [16 Host workflow](lessons/16-husky-workflow.md) | Host folders, logging, and report organization | [Workspace recipe](../playbook/recipes/README.md) |

## Practice and progress

The [local web lab](../labs/README.md) supports lessons 03–05. Fixtures are offline reasoning exercises, not substitutes for authorized Linux, Windows, and AD lab targets. The [90-day calendar](04-90-day-calendar.md) links each day to its reading, objective, video, command drill, and five-question quiz. Start a private answer sheet with `python3 study/scripts/progress.py start DAY`; mark one answer per question, then use the [answer key with practical examples](06-quiz-answers.md). Track quiz score and learning status with the [progress commands](04-90-day-calendar.md#progress-commands). The [readiness rubric](../labs/capstones/01-readiness-rubric.md) records skills you have actually demonstrated; reading a tutorial does not count as a practical result. Keep your [personal progress record](90-progress-template.md) outside tracked Git content if it includes private details.

[Home](../README.md) · [Next: Exam playbook →](../playbook/README.md)
