# Reference sources

Checked 2026-12-07 (Australia/Sydney). The exam control panel and current OffSec instructions override this reference list. Community resources below are pointers for study, not authority for exam rules.

## Official OffSec and standards

| Source | Type / checked | Use | Caveat |
| --- | --- | --- | --- |
| [OSCP Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide) | Official exam rule, checked 2026-12-07 | Structure, duration, restrictions, Metasploit, proof, report and submission | Recheck the live guide and control panel before each attempt |
| [Proctored Exam Requirements FAQ](https://help.offsec.com/hc/en-us/articles/15295546432148-Proctored-Exam-Requirements-FAQ) | Official FAQ, checked 2026-12-07; updated 2026-11-30 | Duration, proctoring, setup, connectivity, screen recording and devices | Current exam email/control panel is specific to your session; FAQ prohibits video recording |
| [OSCP+ Exam FAQ](https://help.offsec.com/hc/en-us/articles/4412170923924-OSCP-Exam-FAQ) | Official FAQ, checked 2026-12-08 | Open-book materials, named tools, AD/Metasploit clarification, scoring link | The Exam Guide remains primary for restrictions |
| [OffSec OSCP+ Exam with AD Preparation](https://help.offsec.com/hc/en-us/articles/4547917816468-OffSec-OSCP-Exam-with-AD-Preparation) | Official preparation guidance, checked 2026-12-07; updated 2026-10-21 | Suggested timeboxes, scan sequencing, cyclical enumeration, AD focus, report practice | Recommendations, not exam allocation rules; the control panel takes precedence |
| [AI Usage Policy in OffSec Exams](https://help.offsec.com/hc/en-us/articles/35549468971156-AI-Usage-Policy-in-OffSec-Exams) | Official policy, checked 2026-12-07 | Confirms AI chatbot restrictions during OSCP exam | Review for updates; this playbook must be used offline during exam |
| [OSCP+ Scaled Scoring FAQ](https://help.offsec.com/hc/en-us/articles/54589877508884-OSCP-Equated-Scaled-Scoring-FAQ) | Official FAQ, checked 2026-12-07 | Scoring transition effective 2026-12-01 08:00 GMT | Do not use raw points to infer outcome under new system |
| [OSCP+ Reporting Requirements](https://help.offsec.com/hc/en-us/articles/360046787731-OSCP-Reporting-Requirements) | Official report guidance, checked 2026-12-07 | Report structure and evidence completeness | Use the Exam Guide for exact exam submission requirements |
| [PEN-200 syllabus](https://manage.offsec.com/app/uploads/2026/03/PEN-200_Syllabus.pdf) | Official syllabus, 2026 PDF checked 2026-12-07 | Course objectives and topic coverage cross-check | The syllabus is not a substitute for full course content/BOK |
| [OSCP Body of Knowledge](https://help.offsec.com/hc/en-us/articles/38543335188756-OSCP-Body-of-knowledge) | Official objective list, checked 2026-12-07 | Check study coverage against current PEN-200 objectives | Does not define exam rules or replace the course/control panel |
| [Nmap Reference Guide](https://nmap.org/book/man.html) | Official project docs, checked 2026-12-08 | Scan options and expected behavior; default scans top 1,000 ports, `-F` scans 100 | Nmap is named in the exam guide; scope and scan effects still matter |
| [OWASP Web Security Testing Guide v4.2](https://wstg.owasp.org/stable/) | Maintained community standard, stable release checked 2026-12-07 | Organize web testing questions | Broad testing reference; not an exam command list or authorization |
| [OWASP Top 10:2025](https://owasp.org/Top10/2025/) | Official OWASP awareness list, checked 2026-12-07 | Current category names for web-risk study notes | Awareness taxonomy, not OSCP exam scoring or a complete test plan |
| [OWASP WSTG v4.2](https://owasp.org/www-project-web-security-testing-guide/v42/) | Versioned testing guide, checked 2026-12-07 | Web test objectives, including manual SQL injection testing | Use the versioned guide for stable references; apply only tests relevant to in-scope services |
| [Pandoc User’s Guide](https://pandoc.org/MANUAL.html) | Official project docs, checked 2026-12-07 | PDF/LaTeX template, metadata, image conversion | Local Pandoc/TeX versions may differ; render and inspect the actual PDF |

## Maintained technical references

| Source | Use | Caveat |
| --- | --- | --- |
| [HackTricks Linux privilege escalation checklist](https://github.com/HackTricks-wiki/hacktricks/blob/master/src/linux-hardening/main-system-information/linux-privilege-escalation-checklist.md) | Branching checklist after local enumeration | Broad and evolving; treat items as hypotheses, verify version and preconditions |
| [HackTricks Active Directory methodology](https://github.com/HackTricks-wiki/hacktricks/blob/master/src/windows-hardening/active-directory-methodology/README.md) | AD enumeration concepts and leads | Not the official exam guide; do not adopt broad spraying or any unclear tool feature |
| [GTFOBins](https://gtfobins.org/) | Check a discovered Unix binary and context | The example only matters if the target version, permissions, and context match |
| [LOLBAS](https://lolbas-project.github.io/) | Research a discovered Windows binary/script/library | A catalog is not proof of an applicable path; validate in authorized scope |
| [Impacket documentation](https://github.com/fortra/impacket) | Confirm installed command syntax and protocol behavior | Tool availability is not permission for every feature; avoid relay, spoofing, or unclear actions |
| [Impacket `rpcdump.py`](https://github.com/fortra/impacket/blob/master/examples/rpcdump.py) | Upstream source checked 2026-12-08; installed help checked against Impacket 0.13.1 | Read-only RPC endpoint-mapper enumeration; query only one observed, in-scope host | Impacket is named by the OffSec FAQ; inspect the exact feature and current exam rules |
| [Impacket `GetUserSPNs.py`](https://github.com/fortra/impacket/blob/master/examples/GetUserSPNs.py) | Confirm current Kerberoast query/request options, checked 2026-12-07 | Match installed package version; output contains sensitive ticket hashes |
| [Impacket `GetNPUsers.py`](https://github.com/fortra/impacket/blob/master/examples/GetNPUsers.py) | Confirm current AS-REP query options, checked 2026-12-07 | Use evidence-derived usernames and one confirmed domain/controller |
| [NetExec documentation](https://www.netexec.wiki/) | Confirm current one-host SMB enumeration syntax, checked 2026-12-07 | NetExec is not separately named by the FAQ; examples exclude execution/modules, lists, and broad host ranges. Recheck current rules |
| [PortSwigger Burp documentation](https://portswigger.net/burp/documentation/desktop) | Current Burp UI/workflow reference, checked 2026-12-07 | Community features and labels may change; this playbook uses manual analysis only |
| [Burp external-browser setup](https://portswigger.net/burp/documentation/desktop/external-browser-config) | Firefox proxy and CA setup, checked 2026-12-07 | Burp's built-in browser is preconfigured and preferred |
| [Burp proxy settings](https://portswigger.net/burp/documentation/desktop/settings/tools/proxy) | Listener and TLS behavior, checked 2026-12-07 | Keep listener on loopback and use only a scoped target |
| [Burp target scope](https://portswigger.net/burp/documentation/desktop/tools/target/scope) | Scope and history filtering, checked 2026-12-07 | Scope configuration does not create authorization |
| [evil-winrm](https://github.com/Hackplayers/evil-winrm) | Confirm current WinRM CLI options, checked 2026-12-07 | `-p` accepts a process argument; protect credentials and avoid shared hosts |
| [GhostPack Rubeus](https://github.com/GhostPack/Rubeus) | Check Kerberos command syntax and output behavior | Tool is named by OffSec FAQ; inspect the exact binary/version and command before use |
| [BloodHound documentation](https://bloodhound.specterops.io/) | Understand current product/collector workflow | OffSec names Legacy/Community and SharpHound; current versions and data handling differ |
| [SecLists](https://github.com/danielmiessler/SecLists) | Upstream wordlist categories and names, checked 2026-12-07 | Lists are candidate data, not evidence or permission for online login attempts |
| [CrackStation](https://crackstation.net/) | Direct lookup for supported unsalted hashes, checked 2026-12-07 | Third-party lookup; hashes leave the local machine; salted/unknown hashes will not be found |
| [Hacker Blueprint: OSCP-like machines](https://hackerblueprint.com/blog/oscp-like-machines) | Secondary overview of practice lists and AD chain gaps, checked 2026-12-07 | Commercial provider; verify recommendations against official labs and current exam scope |
| [TJ Null / NetSecFocus Trophy Room](https://docs.google.com/spreadsheets/d/1dwSMIAPIam0PuRBkCiDI88pU3yzrqqHkDtBngUHNCw8/edit) | Community machine shortlist; PEN-200 tab reported updated 2026-07-18, checked 2026-12-07 | Dynamic sheet; practice selection only, not an exam blueprint or guarantee |
| [LainKusanagi OSCP-like list](https://docs.google.com/spreadsheets/d/18weuz_Eeynr6sXFQ87Cd5F0slOj9Z6rt/edit) | Supplemental community machine selection list, checked 2026-12-07 | Dynamic and author-curated; not authoritative for rules or exam likelihood |
| [0xdf OffSec Exam HTB lists](https://0xdf.gitlab.io/cheatsheets/offsec) | Index to public retired-box writeups and practice lists | Use only after a timed attempt; retired machines are supplemental, not exam evidence |
| [Husky OSCP report generator](https://github.com/TheHuskyHacker/oscp-report-gen) | Reviewed as a report-tool candidate, checked 2026-12-07 | Not incorporated: README sample includes SQLmap and stale points assumptions; defaults store OSID/email/IP/flags in JSON; `--force` overwrites; no visible LICENSE file despite README claim |
| [0xdf HTB Magic write-up](https://0xdf.gitlab.io/2020/08/22/htb-magic.html) | Public retired-machine example of HTTP form analysis and upload validation, checked 2026-12-07 | Old machine/write-up; used only as a pattern source. The playbook rewrites the ideas as controlled, non-shell tests and does not copy its solution |
| [HTB Buff write-up](https://zweilosec.gitbook.io/htb-writeups/windows-machines/easy/buff-write-up) | Public retired-machine example of multipart fields, MIME checks, and filename handling, checked 2026-12-07 | Old retired machine; behavior is app-specific and not evidence that the same bypass applies elsewhere |
| [OWASP WSTG v4.2: Unexpected File Types](https://wstg.owasp.org/v4.2/4-Web_Application_Security_Testing/10-Business_Logic_Testing/08-Test_Upload_of_Unexpected_File_Types/) | Structured file-upload test objectives, checked 2026-12-07 | Use only the parts that fit an observed upload feature and authorized scope |
| [Mermaid CLI](https://github.com/mermaid-js/mermaid-cli) | Mermaid SVG/PNG rendering capabilities | This repo keeps static companion diagrams to avoid runtime network/tool dependencies |

## Candidate OSCP checklists — use critically

- [BlessedRebuS OSCP Pentesting Cheatsheet](https://github.com/BlessedRebuS/OSCP-Pentesting-Cheatsheet): broad enumeration ideas. Its exam statements include 2024-era context; verify individual commands and all current rules.
- [deletehead OSCP Checklists](https://github.com/deletehead/OSCP_Checklists): useful note/folder structure ideas. It contains older scan examples including Masscan and vulnerability-script sweeps; those were not copied into this playbook.
- [brianlam38 OSCP AD cheat sheet](https://github.com/brianlam38/OSCP/blob/main/cheatsheet-active-directory.md): reviewed 2026-12-07 as a candidate for RPC, LDAP, Kerberos, and PowerView topics. Its commands were not copied wholesale; verify each against current upstream help and rules.

No community checklist is a permission source. Verify any action against the current official guide, and do not use a tool/feature whose compliance is unclear.

## Practice machine selection

Complete official PEN-200 exercises and OSCP A/B/C challenge labs first. Then choose unfamiliar retired machines from the current TJ Null sheet and add an AD chain from the course or a clearly labeled community lab. Hacker Blueprint chains practice linked-host enumeration. Keep retired-box writeups closed until after a timed attempt; review only the missed step, then repeat without hints. OffSec does not publish a fixed list of “most likely” services or vulnerabilities; use the control-panel objectives and current course outcomes.
