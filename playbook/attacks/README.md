# Attack and exploitation notes

![Attacks pixel-art banner](../../docs/assets/banners/playbook-attacks-README.svg)

[← Stage sheets](../stages/README.md) · [↑ Exam playbook](../README.md) · [Home](../../README.md) · [Next: Host recipes →](../recipes/README.md)


Use these as focused study references, not as instructions to attack every service. Start with the assigned scope, follow an observed service, and test one evidence-backed hypothesis at a time.

## Contents

- [Web attack workflow and checks](#web)
- [Other attack topics](#other-topics)
- [PEN-200 attack coverage](#pen-200-attack-coverage)
- [Detailed web notes](web/README.md)

## Web

- [01 — Web test workflow](web/01-web-test-workflow.md): application mapping, forms, authentication, upload, traversal, and minimal evidence.
- [02 — Manual SQL injection](web/02-sql-injection.md): controlled baseline and true/false tests; SQLmap is prohibited by the current guide.
- [03 — File inclusion and traversal](web/03-file-inclusion-and-traversal.md): when a real path/file parameter is observed.
- [04 — File upload](web/04-file-upload.md): capture the real multipart request and vary one validation property at a time.
- [05 — Command injection](web/05-command-injection.md): harmless identity checks in an authorized lab.
- [06 — OWASP Top 10 map](web/06-owasp-top-10.md): category taxonomy and relevant manual checks; not an exam prediction.

## Other topics

- [Encoding and crypto](03-encoding-and-crypto.md) — Base64, URL, hex, decimal, ASCII, Unicode, hashes, and TLS.
- [Exploit research](04-exploit-research.md) — identify product/version, inspect sources, validate prerequisites, and report.
- [Passwords and hashes](01-passwords-and-hashes.md) — evidence-based users, offline analysis, wordlist handling, and rule boundaries.
- [Shells and transfers](02-shells-and-transfers.md) — session choice, evidence, scoped tunnels, and necessary transfers.
- [Client-side attacks](05-client-side-attacks.md) — course-lab-only client reconnaissance, Office, Windows Library files, and evidence handling.
- [Memory corruption lab](06-memory-corruption-lab.md) — the course buffer-overflow workflow, from crash and offset to report and cleanup.
- [Advanced tunneling labs](07-advanced-tunneling-labs.md) — Chisel and DNS-tunnel concepts in an isolated course topology.
- [Active Directory attack map](08-active-directory-attack-map.md) — links BOK authentication and lateral-movement methods to the existing command sheet.
- [AV evasion boundary](09-av-evasion-study-boundary.md) — course learning notes and explicit exam caution; no evasion recipe.

## PEN-200 attack coverage

Use the focused page only after its preconditions appear in evidence. The BOK coverage map remains the source for what this playbook covers and what is constrained or still needs course practice.

| Attack family / objective | Start here | Detailed example / command source |
| --- | --- | --- |
| Scope, host discovery, TCP/UDP, DNS, SMB/RPC, SMTP/SNMP | [Recon and services](../stages/01-scope-and-recon.md) | [Service enumeration](../stages/02-service-enumeration.md) |
| HTTP discovery, Burp, API, authentication/session, IDOR/access control | [Web workflow](web/01-web-test-workflow.md) | [Burp notes](../tools/web/burp-community/01-tool-notes.md) |
| SQL injection: manual error, Boolean, UNION reasoning | [SQLi checklist](web/02-sql-injection.md) | [Daily SQLi course coverage](../../study/lessons/05-sqli.md); automated SQL exploitation is prohibited |
| XSS, traversal, LFI/RFI, file upload, command injection | [OWASP manual test map](web/06-owasp-top-10.md) | [Traversal](web/03-file-inclusion-and-traversal.md), [upload](web/04-file-upload.md), [command injection](web/05-command-injection.md) |
| Public exploit research and fixing | [Exploit research](04-exploit-research.md) | [Memory-corruption lab](06-memory-corruption-lab.md) and [compiler notes](../tools/research/gcc/01-tool-notes.md) |
| Client-side reconnaissance, Office macros, Windows Library files | [Client-side course-lab workflow](05-client-side-attacks.md) | [PEN-200 lesson](../../study/lessons/14-client-av.md); do not involve out-of-scope people/devices |
| Passwords, hashes, SSH keys, NTLM/Kerberos artifacts | [Passwords and hashes](01-passwords-and-hashes.md) | [Credential stage](../stages/07-credentials-and-wordlists.md); online list attempts are not in the exam path |
| Linux privilege escalation | [Linux stage](../stages/04-linux-enumeration-and-escalation.md) | [Linux lesson](../../study/lessons/08-linux-privesc.md) |
| Windows privilege escalation | [Windows stage](../stages/05-windows-enumeration-and-escalation.md) | [Windows lesson](../../study/lessons/09-windows-privesc.md) |
| SSH, Windows forwarding, Chisel, DNS tunneling | [Advanced tunneling labs](07-advanced-tunneling-labs.md) | [Scoped pivot notes](02-shells-and-transfers.md); use assigned destinations only |
| Metasploit modules, payloads, sessions, resource scripts | [Metasploit lesson](../../study/lessons/15-metasploit.md) | [Tool restrictions](../05-tool-index.md); one-target restriction and no Metasploit pivoting |
| AD enumeration, AS-REP, SPNs, ticket concepts, host transitions | [AD attack map](08-active-directory-attack-map.md) | [AD command sheet](../stages/06-active-directory-and-transitions.md) |
| Antivirus evasion | [AV study boundary](09-av-evasion-study-boundary.md) | Assigned course lab only unless exact current exam rules clearly allow the exact action |
| Evidence, proof, and final report | [Evidence stage](../stages/08-evidence-and-reporting.md) | [Report template](../templates/08-report-template.md) |

Every example uses placeholders. Replace them only with authorized practice values or targets assigned by the exam panel. Save evidence under the host's private numbered stage folder.


[← Stage sheets](../stages/README.md) · [↑ Exam playbook](../README.md) · [Home](../../README.md) · [Next: Host recipes →](../recipes/README.md)
