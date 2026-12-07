# Exam checklists

This is a preparation aid. The live OffSec control panel and current guide supersede this page.

## System readiness

Complete before the exam, then recheck the short items on exam day.

- [ ] Confirm scheduled start/end with the exam email and current control panel.
- [ ] Read the current exam guide, AI policy, allowed/restricted tools, and proctoring instructions.
- [ ] Confirm the machine running the proctoring client is the machine you will use for all exam activities, as required by the current FAQ.
- [ ] Confirm Kali boots, login works, keyboard layout and terminal are usable.
- [ ] Check local time, timezone, and NTP sync with `timedatectl status`.
- [ ] Check disk space, memory, VPN interface, routes, and basic connectivity.
- [ ] Confirm the report editor, Pandoc/PDF path, screenshot tool, and archive utility work before the exam.
- [ ] Verify the clock script and logging script in an authorized lab. Know how to stop them and find their output.
- [ ] Keep notes, tools, and local wordlists available offline. Avoid updates or installs during the exam unless the current rules allow them.
- [ ] Confirm backup power/network plan and proctor contact method.
- [ ] Eat, hydrate, and protect a realistic rest plan for the 23:45 duration.
- [ ] For Kali/Linux, complete OffSec's proctor test session and confirm screen sharing works under Xorg/X11.

## Start and scope

- [ ] Join the proctor session and complete its checks.
- [ ] Join 15 minutes early and have the required valid photo ID ready. Follow the room scan, screen sharing, and VPN checks from the proctor.
- [ ] Use a private room with no other exam candidate. Show a physical, unexpired government photo ID in English with the required identity details legible to the webcam.
- [ ] Keep proctoring and exam activity on the same machine. Keep phones and other electronics outside the exam area; follow the current break process if you need to leave.
- [ ] Keep the webcam unobstructed and the exam area visible throughout the exam and breaks. If using Kali/Linux, follow the proctor's request to run `troubleshooting.sh` from the exam connectivity pack.
- [ ] Note official exam start, scheduled end, report deadline, timezone, and any exam-specific instructions.
- [ ] Start the exam clock from the scheduled start time in the reminder email, with an explicit UTC offset. Proctor onboarding time does not shift the scheduled exam duration; `--start-now` is for practice only.
- [ ] Read every objective and target detail in the control panel.
- [ ] Note the guide's 24-revert limit and reset rule. Click once per revert, wait for it to finish, and confirm the target-specific control-panel instructions before reverting.
- [ ] Copy only assigned target addresses and host identifiers into the private target board. Never scan outside those entries.
- [ ] Create one private exam overview/report workspace and six private host folders with `bash playbook/scripts/initialize-exam-workspace.sh PREFIX`; use its single report draft for all targets and AD transitions.
- [ ] Start the exam clock and confirm its calculated end time matches the official schedule.
- [ ] Start a separate output-only transcript for the first host before work.
- [ ] Record supplied AD credentials only in a private credential ledger; do not include plaintext credentials in shell command arguments or public notes.

## Recon and enumeration

- [ ] Run one bounded first-pass scan for each in-scope host; save raw output.
- [ ] Run the initial top-1,000 TCP scan with `-sC -sV`; record its port, service, version, and script results. After the full TCP scan, check only newly discovered ports for service/version details.
- [ ] Use service-specific checks only for services that were found.
- [ ] Record commands, timestamps, results, and next action while output is fresh.
- [ ] Mark each idea `Untested`, `Tried / no result`, `Confirmed`, or `Blocked`.
- [ ] Check web content and behavior manually; record useful paths, parameters, redirects, and responses.
- [ ] Check SMB/LDAP/DNS/other directory services only if in scope and present.
- [ ] For AD, map supplied hosts and the domain controller; record the source and exact in-scope service for every credential test.
- [ ] Re-enumerate after new credentials, a new shell, or a new host transition.

## Exploit triage and access

- [ ] State the evidence behind a hypothesis before acting on it.
- [ ] Confirm product/version/configuration and exploit preconditions.
- [ ] Read public exploit source before execution; note original URL and any changes.
- [ ] Prefer a simple, reproducible manual test. Avoid throwing unrelated exploits at a service.
- [ ] Check current exam restrictions before using an ambiguous tool or feature. Stop if permission is unclear.
- [ ] If selecting a Metasploit Auxiliary/Exploit/Post module or Meterpreter payload, choose and record one target before first use, including `check`; the choice is locked even if it fails. Do not use them on another target or pivot with them. The guide gives `msfvenom` and `multi/handler` separate rules; see the live guide before using either.
- [ ] On initial access, record identity, hostname, address, shell type, and the evidence that produced access.

## Local enumeration and movement

- [ ] Enumerate identity, groups/privileges, host/domain, network, services, processes, scheduled work, files, and installed versions.
- [ ] Follow the OS-specific checklist in `04-command-index.md`.
- [ ] Validate a privilege escalation path's actual preconditions before execution.
- [ ] After escalation, verify the resulting identity and host in the shell.
- [ ] For every AD movement, record source host/account, evidence, destination, service, result, and screenshot/log path.
- [ ] Don't assume one credential works on every target; record each result.
- [ ] When a test fails, record why and continue to a different evidence-backed lead.

## Breaks, parking, and resuming

- [ ] At each alarm, write the current evidence, best lead, next exact check, and current status before switching.
- [ ] If two consecutive focused blocks produce no new evidence, park the host and move to the clearest confirmed lead on another target.
- [ ] Keep the proctor session active and follow the current break procedure.
- [ ] Do not video-record exam screens. Take required proof screenshots manually; ask the proctor before taking additional periodic screenshots for history.
- [ ] On return, read the last note and verify the next action before rerunning commands.
- [ ] Take scheduled food/water/rest breaks. Do not use the time plan to skip breaks or override proctor guidance.

## Proof, report, and submission

- [ ] Verify proof filenames and target requirements in the current control panel.
- [ ] Retrieve each required proof in an interactive shell from its original path using the required shell command.
- [ ] Capture the proof value and target IP in the same unaltered screenshot using the required IP command for that OS.
- [ ] Submit each required proof in the control panel before the exam ends.
- [ ] Check every host/AD transition has a reproducible narrative and evidence path in the report.
- [ ] Include exact commands, relevant output, versions, screenshots, and modified exploit details required by the current guide.
- [ ] Review the final PDF visually; check images, code wrapping, page numbers, all targets, and no accidental secrets.
- [ ] Follow exact current archive filename/format/size/upload requirements.
- [ ] Current guide format: `OSCP-OS-XXXXX-Exam-Report.pdf` inside `OSCP-OS-XXXXX-Exam-Report.7z`; no archive password; maximum 200 MB.
- [ ] Upload within 24 hours of the scheduled exam end, even if you finish early. Confirm the portal's current deadline and upload URL.
- [ ] Compare the portal's MD5 for the uploaded archive with the local MD5; re-upload if they differ.
- [ ] Save the receipt and verify the submission completed.

## Cleanup after objectives and report capture

- [ ] First preserve commands, relevant output, screenshots, exploit references, modified source details, and report text needed to reproduce the work.
- [ ] Remove any downloaded application, file, or source code that the current Exam Guide requires you to delete after its objective is complete.
- [ ] Remove temporary local transfer copies and scratch artifacts only after the evidence/report no longer depends on them; keep required source text in the report where the guide requires it.
- [ ] Do not delete or alter target files, installed services, accounts, or machine state as a generic cleanup step. Follow only control-panel or proctor instructions for target changes.
- [ ] Keep the final report, archive, screenshots, logs, credentials, and exam identifiers in the private local workspace; never add them to Git or upload them to an unapproved service.
