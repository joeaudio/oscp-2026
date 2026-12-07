# PEN-200 topic map

This map links the local lesson sequence and the exam playbook to the available numbered course-summary copies. The summary copies are local references and Git-ignored; this map does not republish their transcript text. See the [coverage and boundary table](../playbook/06-coverage.md) for the current playbook's operational depth and unresolved topics.

| Summary group | Topic | Study lesson | Playbook reference | Boundary |
| --- | --- | --- | --- | --- |
| 000–023 | Course workflow, Kali, shell, files, utilities, passive research | [01](lessons/01-workflow.md) | [Workflow](../playbook/01-workflow.md) | Concepts and local practice |
| 024–038 | Scope, DNS, scanning, Nmap, NSE, host discovery | [02](lessons/02-enumeration.md), [13](lessons/13-scanning.md) | [Recon](../playbook/stages/01-scope-and-recon.md) | One assigned host in the exam; subnet discovery is lab-only |
| 039–051 | SMB/RPC, SMTP, SNMP, vulnerability scanning | [02](lessons/02-enumeration.md), [13](lessons/13-scanning.md) | [Services](../playbook/stages/02-service-enumeration.md) | Manual service checks; mass vulnerability scanners are excluded |
| 052–069 | Fuzzing, buffer overflows, registers, shellcode | [06](lessons/06-exploit-triage.md) | [Coverage](../playbook/06-coverage.md) | Practice in isolated course labs; no exam quick-reference recipe |
| 070–080 | Public exploit research, source review, repair, transfers | [06](lessons/06-exploit-triage.md) | [Exploit validation](../playbook/stages/09-exploit-research-and-validation.md) | Verify exact version and preconditions; transfer only as allowed |
| 081–085 | Linux/Windows identity, services, privilege escalation | [08](lessons/08-linux-privesc.md), [09](lessons/09-windows-privesc.md) | [Linux](../playbook/stages/04-linux-enumeration-and-escalation.md), [Windows](../playbook/stages/05-windows-enumeration-and-escalation.md) | Manual checks are the default |
| 086–096 | Client-side and web testing, LFI, SQL injection, proxies | [03](lessons/03-web-method.md), [04](lessons/04-web-attacks.md), [05](lessons/05-sqli.md), [14](lessons/14-client-av.md) | [Web](../playbook/stages/03-web-enumeration-and-testing.md) | SQLmap is prohibited; client-side actions need clear scope |
| 097–109 | Wordlists, password checks, hashes, cracking | [07](lessons/07-passwords.md) | [Credentials](../playbook/stages/07-credentials-and-wordlists.md) | Offline analysis is documented; online list limits need current rule review |
| 110–114 | Port forwarding and SSH/dynamic proxies | [11](lessons/11-pivoting.md) | [Tunnel notes](../playbook/attacks/02-shells-and-transfers.md) | Route only to assigned hosts; Metasploit pivoting is prohibited |
| 115–132 | Metasploit, payloads, sessions, antivirus topics | [15](lessons/15-metasploit.md), [14](lessons/14-client-av.md) | [Tool notes](../playbook/tools/README.md), [coverage](../playbook/06-coverage.md) | Metasploit restrictions apply; AV topics remain constrained/open |
| 133–148 | Simulated assessment, Windows/AD, pivoting, reporting | [12](lessons/12-exam-practice.md), [16](lessons/16-husky-workflow.md) | [Workflow](../playbook/01-workflow.md), [AD chain](../playbook/recipes/02-active-directory-chain.md) | Validate every legacy technique against current scope and rules |

## How to use summaries

1. Try the corresponding lesson or lab without opening a summary.
2. Use a numbered summary to review a concept you already attempted.
3. Check commands against the installed version's help/man page or the upstream project documentation.
4. Before adding a command to an exam quick reference, check the current official guide and label the technique `exam workflow`, `practice only`, `restricted`, or `unclear`.

The summaries are not proof that a course-era tool or feature is currently permitted, and this map does not claim full PEN-200 coverage.
