---
title: "Online Attacks — OSCP Study Summary"
clip: pwk-103
tags:
  - oscp/pwk-video
  - oscp/online-attacks
---
# Online Attacks — OSCP Study Summary

[← Password Profiling](102%20-%20Password%20Profiling%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Medusa →](104%20-%20Medusa%20%E2%80%94%20OSCP%20Study%20Summary.md)

**Search tags:** #oscp/clip/pwk-103 #oscp/bok/password-attacks #oscp/online-attacks

## Contents

- [Summary](#summary)
- [Interpretation](#interpretation)
- [Exam workflow](#exam-workflow)
- [Commands](#commands)
- [References](#references)

## Summary

- An online password attempt sends each candidate to a live authentication service; an offline hash check compares candidates locally and sends no login requests.
- Hydra, Medusa, and Ncrack are introduced as tools that implement service-specific authentication protocols, but this clip runs none and shows no target, command, or result.
- Online attempts can trigger lockouts, rate limits, and alerts. Confirm scope, authentication method, and attempt limits before choosing any procedure.
- Continue to PWK 104–106 for protocol-specific demonstrations; do not infer that a named tool is permitted by the exam guide.

## Interpretation

- The service protocol determines the request format; a generic username/password pair is not enough to build a valid test.
- Online guesses affect a live service and can lock accounts. Offline cracking has a different risk and permission boundary.
- No command or response is demonstrated here. Use the later protocol-specific notes and the current exam rules before selecting a tool.

## Exam workflow

1. Identify the exact in-scope service and account set; determine whether the authentication is HTTP, SSH, FTP, or another protocol.
2. Confirm explicit authorization, allowed attempt rate, lockout behavior, and monitoring constraints.
3. Learn the service’s request format and establish a normal failure response before selecting a manual or automated tool.
4. Record every attempt and response. Stop at the defined limit; do not interpret a generic denial as proof that a username is invalid.
5. Check tool restrictions in the current Exam Guide; this introductory clip does not establish that Hydra, Medusa, or Ncrack is allowed.

## Commands
**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

No executable command is shown: PWK 103 only explains that online tools must construct service-specific authentication requests. Use the next service-specific lesson for concrete syntax, then check its scope, rate-limit, and exam restrictions before use.


## References

- [OSCP+ Body of Knowledge](https://help.offsec.com/hc/en-us/articles/38543335188756-OSCP-Body-of-knowledge)
- [OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)
- [Current OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)

[← Password Profiling](102%20-%20Password%20Profiling%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Medusa →](104%20-%20Medusa%20%E2%80%94%20OSCP%20Study%20Summary.md)
