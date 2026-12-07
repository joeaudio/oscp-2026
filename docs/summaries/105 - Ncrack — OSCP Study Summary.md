---
title: "Ncrack — OSCP Study Summary"
clip: pwk-105
tags:
  - oscp/pwk-video
  - oscp/ncrack
---
# Ncrack — OSCP Study Summary

[← Medusa](104%20-%20Medusa%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Hydra →](106%20-%20Hydra%20%E2%80%94%20OSCP%20Study%20Summary.md)

**Search tags:** #oscp/clip/pwk-105 #oscp/bok/password-attacks #oscp/ncrack

## Contents

- [Summary](#summary)
- [Interpretation](#interpretation)
- [Exam workflow](#exam-workflow)
- [Commands](#commands)
- [References](#references)

## Summary

- Ncrack can test a password list against an identified RDP service; the lesson uses one username and caps connections at one (`CL=1`).
- A reported match applies only to that account on that host. The course password and successful lab result are not reusable target evidence.
- RDP negotiation is comparatively slow; parallelism may be limited and increasing attempts can trigger defenses.
- Ncrack is not named in the current Exam Guide, so the course does not establish exam permission. Use only when the live rules explicitly permit the method and scope/rate limits are clear.

## Interpretation

- Verify RDP is open and the username comes from in-scope evidence or task instructions.
- `CL=1` limits concurrent connections; it does not limit the total candidate count or guarantee no lockout.
- A found credential proves authentication to the tested RDP endpoint only; record it securely and do not assume password reuse.
- Current Exam Guide does not name Ncrack; check official rules before treating it as an exam tool.

## Exam workflow

1. Confirm the target is in scope, TCP/3389 is identified as RDP, and the username/candidate list are authorized.
2. Check lockout rules and exam/tool permission. Use one connection (`CL=1`) and a small list only when approved.
3. Run the lab-shaped command below against the single authorized RDP endpoint; stop on lockout/rate-limit signals.
4. Distinguish “no credential found” from “account has no password”; the test only covers the supplied list.
5. If a match is reported, verify only within the same authorized scope and preserve the credential securely.

## Commands
**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

**Authorized lab only; Ncrack permission is not established for the exam.** This source-aligned example uses one connection and a small candidate file:

```bash
ncrack -v -f --user 'Administrator' -P '/tmp/candidates.txt' rdp://192.0.2.10,CL=1
```

Replace the reserved documentation IP and example file with authorized lab values. `-f` stops after a valid credential; `CL=1` caps concurrent connections at one, not the total attempts. Do not run without known lockout limits.


## References

- [Ncrack reference guide](https://nmap.org/ncrack/man.html)
- [OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)
- [OSCP+ Body of Knowledge](https://help.offsec.com/hc/en-us/articles/38543335188756-OSCP-Body-of-knowledge)
- [Current OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)

[← Medusa](104%20-%20Medusa%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Hydra →](106%20-%20Hydra%20%E2%80%94%20OSCP%20Study%20Summary.md)
