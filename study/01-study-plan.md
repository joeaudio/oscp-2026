# 90-day PEN-200 study plan

## Contents

- [How to use this plan](#how-to-use-this-plan)
- [Coverage priorities from OffSec](#coverage-priorities-from-offsec)
- [Weekly study rhythm](#weekly-study-rhythm)
- [Weeks 1–4: foundations and attack development](#weeks-1-4-foundations-and-attack-development)
- [Weeks 5–8: credentials, escalation, tunneling, and frameworks](#weeks-5-8-credentials-escalation-tunneling-and-frameworks)
- [Weeks 9–12: Active Directory and full workflow](#weeks-9-12-active-directory-and-full-workflow)
- [Days 85–90: consolidate and taper](#days-85-90-consolidate-and-taper)
- [Readiness gates](#readiness-gates)
- [Daily calendar, quizzes, and progress report](#daily-calendar-quizzes-and-progress-report)
- [Source and limits](#source-and-limits)

## How to use this plan

This plan adapts OffSec's current 12-week PEN-200 learning plan to a 90-day calendar: 12 study weeks (84 days) plus six days to catch up, review evidence, and taper. OffSec estimates roughly 20 study hours per week in most weeks, with some weeks at 16 or 24 hours. That is a demanding pace; use the six-day buffer or extend the calendar if you cannot complete the practical work without rushing.

Follow the current PEN-200 modules, module exercises, and labs in the OffSec Learning Platform. The week assignments below summarize the official sequence; they do not replace the course. Lesson links point to this repository's supporting notes, while the [course topic map](02-course-map.md) links the local material to PEN-200 themes. Use the [playbook](../playbook/README.md) for repeatable checklists and the [readiness rubric](../labs/capstones/01-readiness-rubric.md) to track demonstrated skills.

The official learning plan is a study recommendation. Exam scope, permitted tools, requirements, scoring, and submission rules come from the current [exam guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide), current exam control panel, and applicable OffSec policies. Do not infer exam permission from a topic appearing in PEN-200. In particular, review the live restrictions before using any framework, automation, or client-side technique.

## Coverage priorities from OffSec

OffSec's current preparation article highlights five skill areas. Its published percentages are coverage weights, not a raw-score promise or a study-time formula. Use them to keep report writing and AD visible throughout the plan, while following the current exam control panel and scaled-scoring guidance for the actual exam.

| OffSec focus area | Published weight | How this plan practices it |
| --- | ---: | --- |
| Documenting findings | 33% | Daily evidence notes, command/output capture, proof practice, weekly write-ups, and a full report rehearsal. |
| Active Directory | 26% | Domain enumeration, authentication, post-exploitation, host dependencies, and an AD challenge mock. |
| Escalating privileges | 18% | Manual Linux and Windows enumeration and evidence-led validation after initial access. |
| Identifying vulnerabilities | 12% | Scoped reconnaissance, careful service enumeration, manual web testing, and exploit-source review. |
| Exploiting systems | 11% | Course lab exploitation, exploit precondition checks, and reproducible validation. |

OffSec also recommends avoiding rabbit holes, timeboxing standalone targets and the AD set, taking breaks, and moving to another objective when a lead stalls. Its current guidance calls for careful scans, manual follow-up, and fresh enumeration after access changes. These are practice recommendations; the exact exam schedule and target instructions come from the current control panel.

## Weekly study rhythm

Use the following loop for each module or technique:

1. **Learn:** read the assigned PEN-200 material and watch the relevant course video if available.
2. **Practice:** complete the assigned module exercises and labs in the OffSec environment. Use an authorized practice target only when the official plan or your own lab permits it.
3. **Explain:** write a short note in your own words: what you observed, what you tested, the result, and the next step. Keep target data in the private host workspace.
4. **Retest:** close the walkthrough, reset the lab if possible, and repeat the key step from your notes.
5. **Review:** mark each skill `Demonstrated`, `Needs practice`, or `Not attempted` in the readiness rubric. Reading alone is not a pass.

The hour estimates below are OffSec's weekly estimates, not mandatory daily schedules. Split them across your available days. Reserve at least one session each week for practical work and one for reviewing notes and report evidence.

## Weeks 1–4: foundations and attack development

| Days              | OffSec focus and recommended work                                                                                                                                                                                                                                                                                         | Local references                                                                                                                                                             | End-of-week evidence                                                                                                                    |
| ----------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------- |
| **1–7** · ~20 h   | Course orientation, effective learning, report writing, information gathering, and vulnerability-scanning concepts. Complete the assigned information-gathering and scanning exercises, including DNS, Nmap, SMB, SMTP, and SNMP topics. Learn to interpret scan results rather than treating a scanner finding as proof. | [Workflow](lessons/01-workflow.md), [enumeration](lessons/02-enumeration.md), [scanning](lessons/13-scanning.md), [playbook recon](../playbook/stages/01-scope-and-recon.md) | A scoped service inventory with raw evidence, follow-up questions, and a concise report-ready summary.                                  |
| **8–14** · ~24 h  | Web application methodology and common web attacks: Burp workflow, APIs, XSS concepts, path traversal, encoding, LFI/RFI, and command injection. Complete the assigned course exercises.                                                                                                                                  | [Web method](lessons/03-web-method.md), [web attacks](lessons/04-web-attacks.md), [web testing](../playbook/stages/03-web-enumeration-and-testing.md)                        | A repeatable web test note that records request, input, observed response, validation, and evidence.                                    |
| **15–21** · ~20 h | SQL fundamentals and manual SQL injection, including error, UNION, and blind reasoning; client-side attack concepts and target reconnaissance. Keep client-side exercises in the designated course lab and follow current exam restrictions.                                                                              | [SQL injection](lessons/05-sqli.md), [client-side and AV boundaries](lessons/14-client-av.md)                                                                                | A manual SQLi exercise record explaining the evidence for each conclusion; a separate client-side lab note stating scope and outcome.   |
| **22–28** · ~20 h | Locate public exploits, assess source and preconditions, use offline exploit resources, and repair a lab exploit where assigned. Practice cross-compiling/fixing only in the course lab and document changes.                                                                                                             | [Exploit triage](lessons/06-exploit-triage.md), [exploit validation](../playbook/stages/09-exploit-research-and-validation.md)                                               | One exploit-research record: exact product/version evidence, source provenance, preconditions, modifications, test result, and cleanup. |

## Weeks 5–8: credentials, escalation, tunneling, and frameworks

| Days              | OffSec focus and recommended work                                                                                                                                                                                                                                                                                                                         | Local references                                                                                                                                                                                                                       | End-of-week evidence                                                                                                                   |
| ----------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------- |
| **29–35** · ~20 h | Password attacks and authentication: online service-login concepts, offline hash analysis, wordlist mutation, SSH keys, NTLM and Net-NTLMv2 concepts. Practice only against assigned lab accounts and targets; stay within rate and scope limits. Review AV topics as course material, but do not assume a course technique is permitted during the exam. | [Passwords](lessons/07-passwords.md), [credential stage](../playbook/stages/07-credentials-and-wordlists.md), [coverage boundaries](../playbook/06-coverage.md)                                                                        | A lab-only credential analysis note that distinguishes online attempts from offline cracking and records the safe stopping condition.  |
| **36–42** · ~24 h | Linux and Windows privilege escalation. Build a manual enumeration habit: identity, OS/build, privileges, services/processes, scheduled tasks, files, and configuration. Validate a lead before acting; record failed checks.                                                                                                                             | [Linux](lessons/08-linux-privesc.md), [Windows](lessons/09-windows-privesc.md), [Linux stage](../playbook/stages/04-linux-enumeration-and-escalation.md), [Windows stage](../playbook/stages/05-windows-enumeration-and-escalation.md) | One Linux and one Windows lab write-up that another learner can reproduce from evidence and commands.                                  |
| **43–49** · ~20 h | Port forwarding and tunneling fundamentals, including SSH and platform-native forwarding methods. Draw the route before connecting; restrict practice to the isolated course topology.                                                                                                                                                                    | [Pivoting](lessons/11-pivoting.md), [tunnel notes](../playbook/attacks/02-shells-and-transfers.md)                                                                                                                                     | A route diagram and a lab record showing the original path, forward, validation, and teardown.                                         |
| **50–56** · ~20 h | Tunneling through restricted paths and Metasploit fundamentals: module selection, payload types, sessions, post-exploitation concepts, resource scripts, and framework limits. Practice framework use in course labs; verify current exam policy before live use.                                                                                         | [Metasploit](lessons/15-metasploit.md), [tool index](../playbook/tools/README.md), [coverage boundaries](../playbook/06-coverage.md)                                                                                                   | A short lab note comparing a manual validation path with the framework-assisted path and stating which policy applies to each context. |

## Weeks 9–12: Active Directory and full workflow

| Days | OffSec focus and recommended work | Local references | End-of-week evidence |
| --- | --- | --- | --- |
| **57–63** · ~16 h | AD enumeration and authentication: domain context, users/groups, hosts, shares, SPNs, object permissions, BloodHound data concepts, NTLM/Kerberos, cached credentials, and the authentication attacks covered by the current course. Follow the course lab sequence and record where each fact came from. | [AD lesson](lessons/10-ad.md), [AD stage](../playbook/stages/06-active-directory-and-transitions.md), [AD chain recipe](../playbook/recipes/02-active-directory-chain.md) | A domain map and evidence-backed attack hypotheses from an authorized AD lab. |
| **64–70** · ~20 h | AD lateral movement and transition reasoning: test authentication and execution paths taught in the course, including WMI/WinRM, PsExec, and ticket/hash concepts. Learn persistence topics as course theory/lab content; do not create persistence outside an explicitly isolated exercise. | [AD lesson](lessons/10-ad.md), [pivoting](lessons/11-pivoting.md), [AD stage](../playbook/stages/06-active-directory-and-transitions.md) | A complete lab chain with each credential/permission transition evidenced and each host's proof recorded separately. |
| **71–77** · ~20 h | Assemble the PEN-200 workflow end to end. Revisit weak modules, finish remaining course exercises, and practice a full assessment narrative: scope, enumerate, form and test hypotheses, gain access, escalate or move laterally, capture proof, and report. | [Exam practice](lessons/12-exam-practice.md), [workflow](../playbook/01-workflow.md), [checklists](../playbook/03-checklists.md) | A clean, reproducible report draft from an authorized lab, with commands, outputs, screenshots, and remediation where required. |
| **78–84** · ~20 h | Simulate an exam using an OffSec OSCP-grade challenge if available and appropriate. OffSec's plan recommends attempting one OSCP A/B/C retired exam challenge within 24 hours. Use current rules and a private workspace; do not use hints or walkthroughs during the timed attempt. Spend remaining study time reviewing the report and identifying gaps. | [Exam practice](lessons/12-exam-practice.md), [time plan](../playbook/02-time-plan.md), [readiness rubric](../labs/capstones/01-readiness-rubric.md) | Timed attempt log, completed proof/evidence checklist, report review, and a prioritized list of skills still needing work. |

## Days 85–90: consolidate and taper

These six days are the 90-day calendar buffer; OffSec's 12-week plan itself ends with the mock challenge. Use them according to the evidence from Week 12:

| Days | Work |
| --- | --- |
| **85–86** | Reproduce the weakest demonstrated skill in a fresh authorized lab without a walkthrough. If the mock was incomplete, review the evidence and practice the missed step. |
| **87** | Rehearse one short enumeration-to-hypothesis cycle and one privilege or AD transition. Update only notes that were unclear or incorrect. |
| **88** | Rehearse report assembly from existing practice evidence. Verify screenshots, command context, proof procedure, and finding narratives against the current guide. |
| **89** | Check the exam workstation, time zone/clock, logging workflow, backup location, and current exam policies. Do not install or change tools at the last minute unless a verified issue requires it. |
| **90** | Light review or rest. Confirm logistics and use the live OffSec guide/control panel for final requirements. OffSec's current AI policy prohibits AI chatbots during OffSec exams; do not use Codex, ChatGPT, or another AI assistant during the live exam. Recheck the current policy for any rules that apply to post-exam reporting. |

If you have significant `Needs practice` or `Not attempted` results, do not treat Day 90 as a readiness deadline. Extend the plan and repeat the weak modules before scheduling or attempting the exam.

## Readiness gates

At the end of each week, ask:

- Can I explain the evidence that led to each next action, without relying on a walkthrough?
- Can I reproduce the core lab technique from a clean start using my own notes?
- Did I capture enough command output and screenshots to write a factual, reproducible report?
- Did I record unsuccessful checks and stop repeating a lead when no new evidence appeared?
- Are policy-sensitive techniques clearly labeled for practice only, restricted, or needing current confirmation?

Before a timed mock, aim to have completed the assigned module exercises and capstones for the topics in scope, and be able to use the [exam checklists](../playbook/03-checklists.md) without searching through the whole repository. This is a study checkpoint, not an official eligibility or pass guarantee. Use the readiness rubric to record actual demonstrations and unresolved gaps.

## Daily calendar, quizzes, and progress report

Use the [90-day daily calendar](04-90-day-calendar.md) for each day’s reading, objective, key skills, time, command drill, and related IppSec segment. Each day has five progressively harder questions in the [daily quiz](05-daily-quiz.md). Run `python3 study/scripts/progress.py start DAY` to create private answer checkboxes, choose one answer per question, and record your score and learning status. Then review the [answer key](06-quiz-answers.md), which repeats each question, explains the lesson, and gives a practical lab example. The calendar is a working schedule: move tasks forward when needed instead of treating a missed date as a failure.

Track a session and report progress with the standard-library script:

```bash
python3 study/scripts/progress.py start DAY
python3 study/scripts/progress.py complete DAY --quiz-score 4 --status struggled
python3 study/scripts/progress.py report
```

`start DAY` creates a private activity note under `work/study-progress/day-NN/` with answer and status checkboxes. `complete DAY --quiz-score SCORE --status STATUS` checks that day’s box and records completion, score, and status. `report` summarizes checked days, completion percentage, streak, quiz average, flagged days, and activity-file counts without reading note contents. The generated report and activity notes remain under Git-ignored `work/`.

## Source and limits

Official sources checked **2026-12-07**:

- [OffSec PEN-200 Learning Plan – 12 Week](https://help.offsec.com/hc/en-us/articles/15541765522196-OffSec-PEN-200-Learning-Plan-12-Week): sequence, weekly topic coverage, estimated hours, assigned module labs, and final timed challenge recommendation.
- [OSCP+ Body of Knowledge](https://help.offsec.com/hc/en-us/articles/38543335188756-OSCP-Body-of-knowledge): official objective coverage, including reporting, information gathering, scanning, web testing, exploit research, password attacks, privilege escalation, tunneling, Metasploit, and AD.
- [OSCP+ Exam with AD Preparation](https://help.offsec.com/hc/en-us/articles/4547917816468-OffSec-OSCP-Exam-with-AD-Preparation): current preparation approach and exam target structure. Consult the current exam control panel for the objectives assigned to an actual attempt.
- [OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide): exam duration, evidence, documentation, and submission requirements. Recheck this and the control panel before exam day because requirements can change.
- [AI Usage Policy in OffSec Exams](https://help.offsec.com/hc/en-us/articles/35549468971156-AI-Usage-Policy-in-OffSec-Exams): prohibition on AI chatbots/LLMs during OffSec exams. The policy page checked here specifies exam use; it does not state a separate post-exam reporting window, so verify that point in the current candidate instructions.

This repository's lessons are study aids, not a complete reproduction of PEN-200. Some course topics are policy-sensitive or beyond the current exam emphasis; study them in the assigned course labs and verify permission before any exam use. The plan does not promise a pass, predict exam targets, or replace course completion requirements.
