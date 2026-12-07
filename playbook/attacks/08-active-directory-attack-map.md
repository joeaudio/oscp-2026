# Active Directory attack map

**Previous:** [Advanced tunneling](07-advanced-tunneling-labs.md) · **Index:** [Attack notes](README.md) · **Next:** [AV study boundary](09-av-evasion-study-boundary.md)

Use the current [Active Directory stage sheet](../stages/06-active-directory-and-transitions.md) for command syntax and scope controls. This page maps the PEN-200 BOK attack families to that workflow so the command reference stays in one place. A technique in the course BOK is not blanket exam permission: validate the exact feature against the live Exam Guide and target instructions.

## Contents

- [1. Establish the domain picture](#1-establish-the-domain-picture)
- [2. Authentication and credential attacks](#2-authentication-and-credential-attacks)
- [3. Validate one transition](#3-validate-one-transition)
- [4. Post-exploitation and reporting](#4-post-exploitation-and-reporting)
- [Technique-to-command index](#technique-to-command-index)

## 1. Establish the domain picture

Start from the supplied credential and explicitly assigned hosts. Identify which systems are clients, servers, or domain controllers from evidence. Then enumerate services, DNS, SMB/RPC, LDAP, users, groups, computers, shares, SPNs, object permissions, and logged-on context. Do not skip ordinary services because a host is domain-joined.

```bash
nmap -Pn -n -sV --version-light -p 53,88,135,139,389,445,636,3268,5985 "$TARGET"
ldapsearch -x -H "ldap://$DC" -s base namingContexts defaultNamingContext dnsHostName
smbclient -N -L "//$TARGET"
```

Use the [AD stage sections 1–3](../stages/06-active-directory-and-transitions.md#1-read-the-confirmed-ad-service-results) for the ordered commands. When access changes, repeat the relevant queries using the new identity.

## 2. Authentication and credential attacks

| BOK technique | What must be true | Command reference / boundary |
| --- | --- | --- |
| NTLM and Kerberos authentication | Domain, host, account, and authentication method are evidenced | [AD authentication notes](../stages/06-active-directory-and-transitions.md#4-identify-accounts-eligible-for-kerberos-checks) |
| Cached credential concepts | A specific authorized host/session exposes a relevant artifact | Inspect only the course-defined location; keep hashes/tickets private. Do not dump secrets broadly. |
| Password attacks | A user/service and course-lab scope justify the exact test | Offline hash checks are in [password notes](01-passwords-and-hashes.md). Online list attempts are omitted from the exam path because current public rules do not define clear bounds. |
| AS-REP check | Evidence-derived username list and confirmed domain controller | [GetNPUsers example](../stages/06-active-directory-and-transitions.md#4-identify-accounts-eligible-for-kerberos-checks). It requests Kerberos responses; output is sensitive. |
| Kerberoasting | Known domain credential and observed SPN account | [GetUserSPNs example](../stages/06-active-directory-and-transitions.md#5-check-service-principals-with-known-credentials). Crack returned hashes offline only. |
| Silver/service-ticket concepts | Course lab identifies the needed service account key and ticket context | Study in the assigned course lab. Do not forge tickets on exam hosts unless the live objective and policy clearly require and permit the exact action. |
| Domain replication / DCSync concepts | The lab demonstrates the necessary directory replication rights | Treat this as a high-impact lab-only objective; verify rights and cleanup. Do not infer DCSync from ordinary domain access. |

Do not turn a username or hash into a broad password test. A recovered value is a credential lead, not proof that it works on another host.

## 3. Validate one transition

Before testing lateral movement, record source host/account, relationship or credential evidence, destination host/service, and expected result. Test one destination and method. Distinguish:

- authentication succeeded;
- share or service access succeeded;
- remote command execution succeeded;
- a new shell/identity was obtained.

Course methods include WMI/WinRM, WinRS, PsExec, pass-the-hash/overpass-the-hash/pass-the-ticket, and DCOM. Use the [one-host transition section](../stages/06-active-directory-and-transitions.md#8-validate-a-transition-one-host-at-a-time) for current command examples. Metasploit/Meterpreter cannot be used for pivoting and module use is restricted to one chosen exam target. Spoofing/relaying is excluded from the playbook. SSH/Chisel routes are covered in [advanced tunneling labs](07-advanced-tunneling-labs.md).

After every successful transition, establish the new identity/host and enumerate again. Do not continue using assumptions from the previous host.

## 4. Post-exploitation and reporting

The AD chain is not complete when a client shell appears. Record each host's role, local privileges, accessible shares, credentials discovered, graph edges, commands, output, timestamps, and proof separately. Avoid persisting changes in the lab unless a course objective requires it; revert or clean up as directed.

Use the [AD host template](../templates/03-ad-host.md), [transition table](../templates/08-report-template.md), and [evidence checklist](../stages/08-evidence-and-reporting.md). Keep ticket caches, hashes, and passwords private.

## Technique-to-command index

| Technique | Local examples |
| --- | --- |
| SMB/RPC/LDAP enumeration | [AD stage sections 2–3](../stages/06-active-directory-and-transitions.md#2-collect-anonymous-smb-rpc-facts) |
| AS-REP and SPN ticket requests | [AD stage sections 4–5](../stages/06-active-directory-and-transitions.md#4-identify-accounts-eligible-for-kerberos-checks) |
| Known-credential recheck | [AD stage section 6](../stages/06-active-directory-and-transitions.md#6-recheck-one-known-credential-on-observed-services) |
| BloodHound, PowerView, SharpHound, Rubeus | [AD stage section 7](../stages/06-active-directory-and-transitions.md#7-enumerate-ad-relationships-when-a-question-remains) |
| WinRM/WMI/PsExec/PowerShell remote movement | [AD stage section 8](../stages/06-active-directory-and-transitions.md#8-validate-a-transition-one-host-at-a-time) |
| Offline password/hash handling | [password and hash notes](01-passwords-and-hashes.md) |
| Routes between assigned hosts | [advanced tunneling labs](07-advanced-tunneling-labs.md) |

**Related local examples:** [AD study lesson](../../study/lessons/10-ad.md), [AD chain recipe](../recipes/02-active-directory-chain.md), [PEN-200 coverage table](../06-coverage.md).

**Previous:** [Advanced tunneling](07-advanced-tunneling-labs.md) · **Index:** [Attack notes](README.md) · **Next:** [AV study boundary](09-av-evasion-study-boundary.md)
