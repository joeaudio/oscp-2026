---
title: "Client-Side Attacks — Identify Vulnerable Client Software"
clip: pwk-086
tags:
  - oscp/pwk-video
  - oscp/client-side-attacks
---
# Client-Side Attacks — Identify Vulnerable Client Software

[← Linux Weak Services](085%20-%20Linux%20Weak%20Services%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Replacing Shellcode →](087%20-%20Replacing%20Shellcode%20%E2%80%94%20OSCP%20Study%20Summary.md)

**Search tags:** #oscp/clip/pwk-086 #oscp/bok/client-side-attacks #oscp/client-side-attacks

## Contents

- [Summary](#summary)
- [Interpretation](#interpretation)
- [Exam workflow](#exam-workflow)
- [Commands](#commands)
- [References](#references)

## Summary

- Match client software details to a public advisory and use them to judge whether a historical exploit candidate is relevant.
- Verify exact client versions against a primary advisory before trusting an exploit’s label.
- A port-state change is evidence to investigate, not proof of a safe or complete test.
- The old exploit and delivery path are lab-only; the reusable study skill is careful compatibility checking.

## Interpretation

- Verify exact client versions against a primary advisory before trusting an exploit’s label.
- A port-state change is evidence to investigate, not proof of a safe or complete test.
- The old exploit and delivery path are lab-only; the reusable study skill is careful compatibility checking.

## Exam workflow

1. From authorized evidence, record the client OS, browser/version, architecture, and relevant plug-ins.
2. Compare the exact client build with the vendor advisory and the candidate exploit’s stated requirements; PWK 86 concerns the historical MS12-037 / CVE-2012-1876 issue.
3. Before any isolated lab test, record the expected port state with the Windows command below; check it again afterward.
4. Treat a changed listening-port result as a lead only. It does not identify the process, prove a shell, or establish privilege level.
5. Do not reproduce the legacy webpage-delivery exploit outside its disposable authorized VM; the reusable skill is client fingerprinting and compatibility checking.

## Commands
**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

The source-supported Windows check observes whether TCP/4444 is listening in the old lab; it does not execute the exploit or prove access.

```cmd
netstat -an | find "4444"
```

Run before and after an authorized isolated lab test. A `LISTENING` line indicates a local listening socket; identify the process and verify access separately. Do not use the historical exploit delivery steps as an exam command sequence.


## References

- [“Leverage client fingerprinting to obtain information”](https://help.offsec.com/hc/en-us/articles/38543335188756-OSCP-Body-of-knowledge)
- [Microsoft Security Bulletin MS12-037](https://learn.microsoft.com/en-us/security-updates/securitybulletins/2012/ms12-037)
- [OffSec OSCP+ Body of Knowledge](https://help.offsec.com/hc/en-us/articles/38543335188756-OSCP-Body-of-knowledge)
- [Current OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)

[← Linux Weak Services](085%20-%20Linux%20Weak%20Services%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Replacing Shellcode →](087%20-%20Replacing%20Shellcode%20%E2%80%94%20OSCP%20Study%20Summary.md)
