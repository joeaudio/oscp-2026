# Research decisions and caveats

## Modern tools and deeper web examples — 2026-12-07

- **NetExec (`nxc`):** added as an unlisted-tool candidate, not as exam-approved by default. The current FAQ names CrackMapExec; NetExec is a separate modern project. Examples are limited to one observed SMB host and one known credential, and exclude lists, remote command execution, and modules. Verify the exact current rule and feature with OffSec before any exam use.
- **Pivoting:** the current OSCP+ FAQ says AD pivoting may be required. The Exam Guide's explicit no-pivot rule applies to Metasploit/Meterpreter. OpenSSH forwarding and a narrow ProxyChains example are documented only for an assigned destination behind an authorized foothold; tool-specific status remains feature-based, and scope cannot expand.
- **Burp:** documented using current PortSwigger Community workflow. Listener is loopback `127.0.0.1:8080`; scope is a single observed origin; use Proxy, history, Repeater, Decoder, and Comparer manually. Automated scans, credential attacks, and AI features are excluded.
- **Web upload/parameter tests:** expanded from public retired-lab patterns (HTB Buff and Magic) and OWASP WSTG. Examples are rewritten, use placeholders/disposable data, and distinguish upload acceptance from server-side execution. Public writeups are illustrative only, not OSCP evidence or rule sources.
- **Encoding:** standard-library conversions for Base64, URL encoding, hex, decimal, ASCII, Unicode, and common text encodings are included. These are interpretation helpers, not encryption or credential concealment.

## Command expansion and candidate references — 2026-12-07

- The current guide requires reproducible steps, commands and console output; required proof is shown in an interactive shell from its original path with target-IP context. It prohibits automatic exploitation, mass vulnerability scanning, spoofing and chatbots.
- Community command lists were reviewed as candidates, not copied wholesale. Selected examples use manual decision points. No source provides a reliable public prediction of exact vulnerabilities that are “most likely” to score.
- TJ Null, LainKusanagi and Hacker Blueprint lists are optional practice selectors. Finish official course labs first; use retired-box writeups only after a timed attempt.
- The Husky report generator was reviewed but not vendored because the reviewed README/code raise stale scoring assumptions, an example SQLmap command, OSID/email/IP/flag storage, overwrite behavior, and license-verification concerns. The existing private Pandoc flow avoids those issues.
- Local PWK notes were reviewed at summary and master-command-sheet level. Playbook explanations are original paraphrases, not transcript excerpts. Demos involving mass scans, automatic exploitation, broad password attempts, persistence, or evasion are not promoted as exam tooling.
- The PEN-200 BOK includes password/login attack objectives, but the current Exam Guide does not give explicit bounds for online password-list attempts. This playbook documents private lab candidate generation and offline hash analysis; it omits online list attempts from the exam workflow until the exact action is confirmed with OffSec. This is a compliance gap, not a claim that the guide explicitly prohibits all password attacks.

**Checked:** 2026-12-07 (Australia/Sydney). Official pages are live; recheck them and the exam control panel before an attempt.

## Current official facts used

- The current exam guide describes three standalone hosts and a three-host AD set, a 23-hour-45-minute exam, required attack documentation, and a 24-hour report-upload window. Proof contents must be entered in the control panel before the exam ends; each required proof must be shown in an interactive target shell in a screenshot with the target IP. The guide is the authority for exact proof paths and screenshots.
- The 24-hour report window begins at the scheduled exam end even if the exam is ended early. The guide currently requires a PDF inside an unpassworded `.7z` archive, a prescribed OSID-based filename, and a 200 MB maximum.
- The guide states a limit of 24 machine reverts, with one reset of that limit. The target control panel shows machine-specific objectives and revert controls; wait for each revert and follow its instructions.
- The guide's raw allocation is 60 points across standalones (20 each: initial access and privilege escalation) and 40 for the AD set (10, 10, and 20 by host). Starting 2026-12-01 08:00 GMT, equated scaled scoring determines the result; use the control panel for objectives and do not infer a pass from raw points alone.
- The AD set starts from supplied credentials. The guide describes a one-target restriction for Metasploit modules and Meterpreter; do not use them against another target or for pivoting. Check the current wording before exam day.
- The guide prohibits spoofing, commercial tools/services, automatic exploitation, mass vulnerability scanners, AI chatbots, and functions that perform prohibited actions. It names Nmap/NSE, Nikto, Burp Free, and DirBuster as allowed examples. For tools or functions not named there, this examples are non-exhaustive: OffSec says tools are allowed if they do not perform restricted actions. Check the exact feature/action; treat uncertain behavior as unresolved.
- The guide also restricts downloading applications, files, or source code from the exam environment except when necessary to compromise a target; any such item must be deleted after the objectives are complete.
- The proctor FAQ requires Linux candidates to complete a test session, recommends Xorg/X11 for screen sharing, requires the proctoring host and exam activity on one machine, and prohibits video screen recording. Required proof screenshots are still captured manually. Extra periodic screenshots are marked for proctor clarification rather than assumed okay.
- For exams starting on or after 2026-12-01 08:00 GMT, OffSec says not to infer the result from raw points alone because equated scaled scoring applies.
- The current OSCP+ FAQ prohibits chatbots during both the exam and the exam reporting phase. Do not use AI during either phase or send exam material to an AI service.
- OffSec's preparation guide recommends 2–3 hours per standalone, 4 hours for the AD set, up to two hours of privilege escalation after a shell, light initial scans, manual service interaction while longer scans run, and no heavy simultaneous scans across targets. These are workflow suggestions; follow the current control panel's objectives and points.

## What the research changed

- Time limits in `02-time-plan.md` are recommendations, not OffSec allocations. The plan budgets all 23:45, includes break time, and reserves a final proof and report block; the control panel and scheduled end time take precedence.
- Community checklists are useful for note organization, but some contain old exam facts, broad scanning, or automation. They were not copied as authority. The local Husky recon pipeline and toolbox are not automatically exam-safe; inspect their exact behavior and avoid any ambiguous automation.
- The course summaries themselves flag incomplete coverage of current report writing, modern web/API work, current AD authentication/lateral movement, and advanced tunnelling. The playbook identifies these as study gaps rather than filling them with unverified course claims.
- No Figma file, exported design, or design tokens were found in the repo or searched Documents locations. The visual system is a compact fallback; it is not represented as Figma-derived.
- The PDF uses Pandoc’s default LaTeX template with a small local style header. Static companion images are embedded for the two Mermaid diagrams because Pandoc’s LaTeX output does not execute Mermaid. Their Markdown source remains available for Obsidian and GitHub rendering.

## Confidence and open checks

| Topic | Confidence | Recheck before exam |
| --- | --- | --- |
| Duration, target structure, proof and submission | High: current official guide/FAQ | Yes: exam control panel and scheduled email |
| Tool or feature not expressly named by OffSec | Unclear by design | Ask OffSec; do not assume it is allowed |
| Suggested timeboxes and alarm offsets | Personal workflow only | Adjust to actual start, scope, and remaining time |
| Community cheat-sheet commands | Mixed; candidate references only | Verify each command and current restrictions |
| Course coverage map | Based on local summary titles and master sheet | Use official current PEN-200 BOK for gaps |

## Source priority

1. Current exam control panel and official OffSec exam/proctoring rules.
2. Current official PEN-200 syllabus and learning-platform material.
3. Official tool documentation and maintained project documentation.
4. Community checklists and cheat sheets, used only as pointers to verify.
