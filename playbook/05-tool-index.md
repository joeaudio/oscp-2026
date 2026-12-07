# Tool index and exam-use notes

Use this to answer “which tool belongs here?” Start with the service or evidence you already found. OffSec's FAQ says its allowed list is non-exhaustive, but the exact feature must not perform a restricted action. Tool installation is not approval. If a feature is unclear, skip it until verified.

## Recon and service enumeration

| Tool | Use in this playbook | Exam status / guardrail |
| --- | --- | --- |
| Nmap | One-target port/service checks; `-oA` saves evidence | Named by the Exam Guide, including NSE. No mass vulnerability categories or out-of-scope scans |
| `curl`, `nc`, `dig`, `openssl s_client` | Manual HTTP, banner, DNS, and TLS checks | Not individually named; simple manual queries. Use only against observed in-scope services |
| `smbclient`, `rpcclient`, `ldapsearch`, `snmpwalk`, FTP/mail/database clients | Narrow protocol queries | Not individually named in the guide examples; assess exact action and scope |
| `enum4linux-ng` | SMB/RPC summary enumeration | Not named in the FAQ; inspect version/options and output. Prefer individual queries if a broad summary is unnecessary |
| Gobuster/DirBuster | Content discovery using a small, appropriate list | DirBuster is named; Gobuster is not. Directory discovery is not blanket approval for credential attempts or heavy request rates |
| WhatWeb | Identify web technologies from observed pages | Not named; use the banner as a lead, not proof |
| ffuf / feroxbuster | Low-rate path/content discovery on one observed web host | Not explicitly named by the FAQ; inspect exact behavior, rate, scope, and current rules; not a vulnerability scanner or login tool |
| Nikto | Focused web checks after HTTP is observed | Named by the guide; do not treat findings as confirmed or run against unscoped systems |
| Burp Suite Community | Inspect and manually edit one web request at a time | Burp Free is named. This playbook uses proxy/history/repeater/decoder/comparer only; no automated scans, credential guessing, or AI features |
| SearchSploit / browser-based exploit research | Find and inspect a candidate matching observed product evidence | Not a finding by itself. Read source and verify prerequisites before running |

## Active Directory

| Tool | Use in this playbook | Exam status / guardrail |
| --- | --- | --- |
| Impacket | Targeted SMB, LDAP, Kerberos, and remote-session tools | Named in the FAQ. Verify exact script/version/flags; never assume every Impacket feature is approved |
| BloodHound Legacy/Community + SharpHound | Answer a specific domain-relationship question | Named by the FAQ. Review collection options and scope; store collected data privately |
| PowerView | Narrow read-only domain, group, computer, and SPN queries from an authorized Windows session | Named by the FAQ. Use only a specific query that answers a question |
| Rubeus | Kerberos ticket/SPN checks from an authorized Windows session | Named by the FAQ. Review exact command and keep ticket material private |
| evil-winrm | Interactive PowerShell access over confirmed WinRM | Named by the FAQ. CLI password argument may be visible to local process inspection |
| CrackMapExec | Historically named by the FAQ for SMB/AD operations | Tool name is named; broad host lists, password lists, and any restricted feature are not approved by that fact. This playbook uses prompt-based clients for known credentials |
| NetExec (`nxc`) | One-host SMB/AD facts and known-credential share checks | Not separately named by the FAQ; use as an unlisted tool. The note excludes remote command execution, modules, lists, and broad CIDRs; verify exact feature/rules before exam use |
| PowerShell Core / `Enter-PSSession` | Interactive Windows remoting where available | FAQ explicitly recognizes PowerShell Core sessions as shells. Confirm the remote endpoint/credential and scope |
| Responder | Not used by this playbook | FAQ names it but explicitly disallows poisoning/spoofing |
| Mimikatz, Empire, Covenant, PrintSpoofer | Not needed for the command path here | Named in the FAQ; this is not approval for every feature or a reason to run them without a specific objective |

## Local enumeration, passwords, and reporting

| Tool | Use in this playbook | Exam status / guardrail |
| --- | --- | --- |
| Linux shell and Windows built-ins/PowerShell | Manual post-access inventory and validation | Use the exact commands in the Linux/Windows sheets; avoid dumping secrets into logs |
| John the Ripper / Hashcat | Offline analysis of a hash obtained in scope | Keep hash and candidate files private. This playbook does not connect candidates to online logins |
| SecLists | Wordlists for content discovery, private lab candidates, and offline hash work | Installed at `/usr/share/seclists`; choose a proportionate list. Online password-list use remains unresolved in official exam docs |
| CrackStation | Optional direct lookup of one unsalted hash | Ordinary online resource, not a search engine or AI; hash is sent to a third party. Use only when current exam guidance and your judgment permit disclosure |
| `script` | Terminal output and timing log | Local logger only; no separate input log. Command echo can expose secrets placed in arguments |
| Pandoc + local LaTeX engine | Render private report Markdown to PDF | Report formatting only; inspect the final PDF and screenshots manually |
| 7-Zip | Create the required unpassworded `.7z` report archive | Packaging only; compare local MD5 with the portal result |

## Tools excluded from the exam path

- SQLmap and other automatic exploitation features: explicitly prohibited by the guide.
- Mass vulnerability scanners and broad vulnerability-scan profiles: explicitly prohibited.
- Spoofing, poisoning, and out-of-scope discovery: explicitly prohibited or out of scope.
- The existing Husky subnet recon script: it runs broad scans, vulnerability scripts, and community-string guesses; it is practice-only and not used by this playbook.
- Pivoting may be required for the AD set according to the current OSCP+ FAQ. Metasploit/Meterpreter cannot be used to pivot. Other proxy/tunnel tools are not named individually; use only an exact action that routes to a control-panel-assigned host, and do not expand scope or evade proctor controls. See the [scoped pivot workflow](attacks/02-shells-and-transfers.md#pivot-only-to-assigned-hosts).
- LinPEAS, WinPEAS, pspy, and similar collectors have separate local lab notes but are not in the default exam command path. The guide/FAQ does not name them; inspect the exact release/behavior, output sensitivity, and current rules before considering use. Manual built-in commands remain the default.
- Password-list attempts against exam services are omitted because current official docs do not define clear bounds. See the credential sheet and research decisions.

## Local readiness check

Confirm the tool you need exists and inspect its own help before relying on it. Optional tools are not installed by this playbook.

```bash
command -v nmap smbclient rpcclient ldapsearch impacket-GetUserSPNs evil-winrm pandoc 7z
nmap --version
impacket-GetUserSPNs -h
evil-winrm -h
```

If a local binary is absent, check the configured toolbox path first. `check-tooling.sh` honors `OSCP_TOOLBOX_DIR`, then `HUSKY_TOOLS_DIR`, then selects `/opt/toolbox` when present and falls back to `/opt/tools`. Do not add tools on exam day. Record the version and test the exact non-destructive path in an authorized lab before relying on it.
