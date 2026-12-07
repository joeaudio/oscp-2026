# Audit findings, improvements, and open gaps

This is a living review record, not a guarantee that the guide or a future exam is unchanged. Official pages below were checked on 2026-12-07 (Australia/ Sydney). Recheck them and the control panel before every attempt.

## Verified corrections in this review

| Finding | Evidence | Change | Status |
| --- | --- | --- | --- |
| Recon instructions used a top-100 first scan, then repeated service/version checks; the Nmap output from a practice AD host already showed `-sC -sV` results. | Local scan review and [Nmap port selection documentation](https://nmap.org/book/man-port-specification.html) confirm `-F` scans 100 ports while Nmap defaults to 1,000. | Reordered recon around one top-1,000 `-sC -sV` scan; added automatic port extraction, new-port comparison, AD port-to-service links, and removed duplicate AD scans. Updated the one-host helper to automate extraction. | Fixed; fake-Nmap smoke check, shell syntax, port extraction, and targeted content review passed. Full guard remains blocked by unrelated untracked images under `study/notes/`. |
| The old report flow rendered/packaged a PDF from one host folder, which could produce a submission missing other hosts. | Current [Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide) requires a single PDF report in a single `.7z` archive. | Added one private exam workspace with one master report and six private host evidence folders. Render/package scripts now take the exam label. | Fixed; end-to-end local test passes |
| Report packaging did not verify the selected input had a PDF signature. | Local review of `package-report.sh`. | Added `%PDF-` signature check before copying and archiving. | Fixed; exercised by workflow test |
| Pandoc could not resolve proof screenshots stored in per-host folders while rendering the exam-level report. | End-to-end render warned that the relative evidence image could not be fetched. | Added the private exam/target paths to Pandoc's resource path and made the workflow test fail on unresolved images. | Fixed; test passed without image warnings |
| The old size check allowed a file slightly above 200,000,000 bytes. | Current guide says maximum 200 MB without specifying decimal/binary units. | Set the helper limit to 200,000,000 bytes, a conservative interpretation. | Fixed; recheck portal's live limit before upload |
| Playbook wording incorrectly treated pivoting generally as prohibited/unclear. | Current [OSCP+ FAQ](https://help.offsec.com/hc/en-us/articles/4412170923924-OSCP-Exam-FAQ) says AD pivoting may be required; current [Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide) specifically prohibits Metasploit/Meterpreter pivoting. | Clarified scope and added one-destination SSH forwarding and SOCKS examples. ProxyChains remains subject to feature/action review; it cannot expand scope. | Fixed in docs; recheck current instructions |
| Requested study summaries were not in the repo workspace. | Local study folder contains numbered summaries 000–148 and a master command sheet. | Copied them to `docs/summaries/` with numbered heading-based names. Course-derived content files are Git-ignored; only a general index is tracked. | Fixed locally; verify ignore before public changes |
| Existing tests did not exercise the full exam-workspace → PDF → archive workflow. | Test inventory showed unit tests for the clock, validator, and wordlist helper only. | Added `tests/test_workflow.sh` and wired it into `setup/verify.sh`. It uses fake content/OSID, no network, and cleans its workspaces. | Fixed; passed locally |
| Cleanup steps were implicit. | Current guide says target-sourced downloads necessary for compromise must be deleted after objectives; report evidence must remain complete. | Added a cleanup checklist that preserves evidence first and avoids generic destructive changes on targets. | Fixed in docs |
| Timer examples could lead a candidate to start the exam clock after onboarding. | Proctor FAQ says the duration remains constant from the scheduled exam start regardless of pre-exam duration. | Marked `--start-now` practice-only and require scheduled start plus explicit UTC offset on exam day. | Fixed in docs |
| The first coverage map described the local summaries but did not map all current BOK domains and gaps. | Official [OSCP+ BOK](https://help.offsec.com/hc/en-us/articles/38543335188756-OSCP-Body-of-knowledge), updated 2026-04-23 and checked 2026-12-07. | Added a coverage matrix marking covered, constrained, partial, and open domains, including client-side, exploit fixing, AV, passwords, advanced tunnelling, and AD lateral movement. | Fixed as a disclosure; open rows require current course labs and/or OffSec rule clarification |
| The tool checker manifest was narrower than the dedicated tool-note library, and its success could be read as a complete availability or approval check. | Compared all 95 `01-tool-notes.md` files with the manifest and read the checker output. | Added omitted everyday clients/utilities and explicitly states the manifest is selected coverage and package presence never means exam approval. | Fixed; inventory remains intentionally selected |
| The client-side BOK link incorrectly included buffer-overflow summary numbers. | Compared the linked range with `02-course-map.md`. | Corrected the coverage row to point to summaries 086–096 only. | Fixed |
| The local setup check cannot currently report a complete/up-to-date OSCP tool environment. | Ran `setup/verify.sh` and `playbook/scripts/check-tooling.sh` on 2026-12-07; both use local installed-package and APT-cache metadata only. | Confirmed the compiler, Burp, feroxbuster, John, Hashcat, RDP client, 7-Zip, coreutils, FTP, NFS client, systemd, APT, PostgreSQL client, and SQLMap have newer local candidates. MySQL/MongoDB/Redis/hashid and legacy CrackMapExec commands are absent; SharpHound is absent from the local toolbox. Optional absences are not required by the core workflow. | Open; refresh package metadata and decide which optional tools are actually needed before exam prep. No packages were installed or updated during this review. |
| Repository folders and launch paths had drifted, leaving duplicate root cheat sheets and stale Husky examples. | Reviewed the complete tree, local Git changes, shell scripts, and Markdown links. | Consolidated active material under `study/`, `playbook/`, `labs/`, `setup/`, and `tests/`; removed redundant cheat sheets and stale Husky examples from the public tree; rewrote the host-workflow lesson and repaired links. A private snapshot was saved before the moves. | Fixed; offline checks passed except the package-freshness check above |

## Current official facts represented

- OSCP+ structure: three stand-alone targets and one three-host AD set; total exam duration 23 hours 45 minutes; 24-hour report window begins at scheduled exam end.
- The control panel supplies actual objectives/points. Scaled scoring applies to exams starting on or after 2026-12-01 08:00 GMT; do not infer the result from raw points alone.
- Each required proof must be read from its original location in an interactive shell using `cat` or `type`, entered in the control panel before exam end, and shown with the target IP in a screenshot.
- Submission is one PDF inside an unpassworded `.7z`, exact OSID-based names, max 200 MB. The uploaded MD5 must match the local archive. Include only the accepted PDF format inside the archive.
- AI chatbots are prohibited during both the exam and reporting phase. Do not share exam content with an AI or other person.
- Proctored Linux candidates must complete an OffSec test session; the FAQ recommends Xorg/X11. No video screen recording; webcam/proctor session remains active through breaks.
- Metasploit modules and Meterpreter lock to one chosen target on first use; they cannot be tested across targets or used for pivoting. The handler and `msfvenom` have separate permissions in the guide.
- Pivoting may be required for AD. Any route must lead only to assigned in-scope hosts. Tool and feature restrictions still apply.

Sources: [Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide), [Exam FAQ](https://help.offsec.com/hc/en-us/articles/4412170923924-OSCP-Exam-FAQ), [Proctored Exam FAQ](https://help.offsec.com/hc/en-us/articles/15295546432148-Proctored-Exam-Requirements-FAQ).

## Open gaps and known limits

| Gap or unknown | Why it cannot be resolved here | Current handling / next action |
| --- | --- | --- |
| Exact target addresses, objective proof paths, scoring details, and topology | They are unique to the candidate's control panel and appear at exam start. | Fill the private exam overview from the live panel. Do not infer from recipes or past notes. |
| Future exam vulnerabilities/services | OffSec does not publish a reliable prediction of specific boxes or vulnerabilities. | Practice the current BOK and unknown retired machines; treat recipes as workflow drills, not predictions. |
| Whether every unlisted tool/action is permitted | OffSec's list is non-exhaustive and permission depends on the actual feature/action; OffSec may not pre-approve other tools. | Use named examples where possible. Inspect the action, avoid prohibited features, and omit anything uncertain. |
| Online password-list attempt boundaries | Current official docs do not specify a clear rate/scope boundary for this action. | Not included in the live command path. Use password lists offline or in isolated practice until the exact exam action is clear. |
| Sharing an exam-derived hash with an online reverse-lookup service | Open-book rules permit online resources but exam content must not be shared; exact disclosure classification is not stated. | Use local offline analysis for exam material. Direct lookup is documented as optional only for non-exam/lab hashes or when current instructions clearly permit disclosure. |
| Current versions of remote toolbox binaries | No trusted source hash/version is stored for every local copy; offline SHA256 proves identity only relative to itself. | Checker reports presence/hash and warns freshness cannot be verified offline. Compare with trusted current upstream releases before exam day. |
| Current package versions | `check-tooling.sh` reads the local APT cache only and makes no network request. | Refresh APT metadata when appropriate, then rerun. Current local check found cached updates; see final verification output. |
| SharpHound local copy | Checker did not find `/opt/tools/ad/SharpHound.exe`. | Not required for the manual workflow; obtain only from a trusted source during preparation if needed, verify integrity and current rules. |
| Course summary coverage | These are local summary documents, not the full current course platform or a complete BOK audit. | See [study course map](../study/02-course-map.md); compare against the current official syllabus/BOK and course content. |
| Report truth and image context | A script can check headings, placeholders, path existence, and PDF/archive structure, but cannot prove commands ran or screenshot contents are genuine. | Manually compare every report statement, proof screenshot, and timestamp against original private evidence. |

## No-duplicate navigation rule

- `01-workflow.md` is the main sequence and stuck-recovery loop.
- `stages/` is the ordered stage-by-stage command source of truth.
- `tools/<category>/<tool>/01-tool-notes.md` is the tool-specific lookup; the same short syntax may appear in stage sheets for quick use.
- `recipes/` contains one standalone-host recipe and one AD-chain recipe; both point to stage sheets for detail.
- `templates/` are blank private-use forms. Filled data belongs under ignored `work/` paths.

## Revalidation checklist for future edits

- [ ] Check the live official guide, exam FAQ, and proctor FAQ; update the checked date and identify exact changed sections.
- [ ] Check every changed command against the local installed tool help and current upstream documentation; do not infer permission from presence.
- [ ] Run `bash -n` on shell scripts and `python3 -m unittest discover -s tests -t . -p 'test_*.py'`.
- [ ] Run `bash ../tests/test_workflow.sh` from the repository root for workspace/report changes.
- [ ] Render and visually inspect a PDF after template changes.
- [ ] Run `git diff --check`, the public-content guard, Git ignore checks, and inspect both tracked and untracked changes before staging anything.
- [ ] Confirm private course summaries, target data, credentials, logs, screenshots, archives, and PDFs remain ignored.
