---
title: "Metasploit Framework — SNMP Enumeration"
clip: pwk-117
tags:
  - oscp/pwk-video
  - oscp/snmp-modules
---
# Metasploit Framework — SNMP Enumeration

[← Metasploit: Auxiliary Modules](116%20-%20Metasploit%20Framework%20%E2%80%94%20Auxiliary%20Modules.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Metasploit: SMB Enumeration and Global Options →](118%20-%20Metasploit%20Framework%20%E2%80%94%20SMB%20Enumeration%20and%20Global%20Options.md)

**Search tags:** #oscp/clip/pwk-117 #oscp/bok/metasploit-framework #oscp/snmp-modules

## Contents

- [Summary](#summary)
- [Interpretation](#interpretation)
- [Exam workflow](#exam-workflow)
- [Commands](#commands)
- [References](#references)

## Summary

- The lesson selects `auxiliary/scanner/snmp/snmp_enum`, checks its required options, sets `RHOSTS` and `THREADS 10`, then identifies hosts responding to the public community in its lab range.
- SNMP commonly uses UDP/161. A response can disclose system/interface details; public access is a community-string configuration, not proof of write access.
- For an exam-sized check, target only the authorized host supported by evidence and keep concurrency low. The clip's 10-thread range scan is lab-only and not an exam-permission claim.
- A timeout is inconclusive: UDP filtering, SNMP version/community mismatch, and service state can affect results.

## Interpretation

- `show options` determines the selected module's actual requirements; do not assume every SNMP scanner uses the same version or community inputs.
- Limit `RHOSTS` to the intended host and reduce `THREADS` for a single-host check. Confirm which community string/version is tested before interpreting no response.
- Record returned system details as leads; do not infer SNMP write permissions from read-only enumeration.

## Exam workflow

1. Confirm the host is in scope and UDP/161 is a relevant next check from prior enumeration.
2. In an authorized lab, select the lesson module and inspect its description/options: `use auxiliary/scanner/snmp/snmp_enum`, then `show options`.
3. Set one authorized host and a single worker; inspect options again before running. Confirm the installed module's community/version behavior in `info` and its options.
4. Run only if allowed. Record returned system details and validate useful leads; no response does not establish SNMP is absent.
5. Keep the course's subnet/10-thread scan as a lab demonstration, not an exam command.

## Commands
**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

**Single-host lab example; verify module options and exam rules before running.** The course uses a range and ten threads; this uses one documentation address and one worker.

```text
search snmp
use auxiliary/scanner/snmp/snmp_enum
info auxiliary/scanner/snmp/snmp_enum
show options
set RHOSTS 192.0.2.10
set THREADS 1
show options
run
```

`192.0.2.10` is a documentation address; replace it with one authorized lab host. `run` sends network requests. Check the module's actual community/version behavior first. A response can reveal SNMP system details; no response does not prove SNMP is absent. Metasploit use remains subject to the current exam guide.


## References

- [Current OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)

[← Metasploit: Auxiliary Modules](116%20-%20Metasploit%20Framework%20%E2%80%94%20Auxiliary%20Modules.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Metasploit: SMB Enumeration and Global Options →](118%20-%20Metasploit%20Framework%20%E2%80%94%20SMB%20Enumeration%20and%20Global%20Options.md)
