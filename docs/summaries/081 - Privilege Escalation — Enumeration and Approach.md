---
title: "Privilege Escalation — Enumeration and Approach"
clip: pwk-081
tags:
  - oscp/pwk-video
  - oscp/privilege-escalation
---
# Privilege Escalation — Enumeration and Approach

[← Powershell Transfers](080%20-%20Powershell%20Transfers%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Linux root →](082%20-%20Linux%20root%20%E2%80%94%20OSCP%20Study%20Summary.md)

**Search tags:** #oscp/clip/pwk-081 #oscp/privilege-escalation

## Contents

- [Summary](#summary)
- [Interpretation](#interpretation)
- [Exam workflow](#exam-workflow)
- [Commands](#commands)
- [References](#references)

## Summary

- Privilege escalation means moving from the access you already have to a more privileged account or capability; first establish the current identity and groups.
- The clip names three broad lead classes: vulnerable/outdated software, administrative misconfiguration, and human error. Treat each as a hypothesis to investigate with host evidence.
- Exploiting privileged services, drivers, or kernel functions is one path and can destabilize the host. Enumerate before choosing an exploit; do not start with a kernel exploit merely because one is available.
- This introduction gives no complete command workflow. Continue with the focused Linux and Windows privilege-escalation lessons and verify any privilege change afterward.

## Interpretation

- The goal is a specific privilege boundary crossing, not simply obtaining another shell. Record the starting user and the exact privilege gained.
- Separate enumeration from exploitation: collect OS, version, group, permission, service, and configuration evidence, then match a candidate to it.
- A kernel or service exploit may crash the target. Prefer a supported, lower-impact path and keep the assessment scope and recovery constraints in mind.

## Exam workflow

1. Confirm the foothold is in scope and record the current identity and groups with `id`.
2. Identify OS, version, architecture, and accessible services/configuration before selecting a privilege-escalation path.
3. Test one evidence-backed lead at a time: verify its vulnerable version or unsafe permission before attempting a change.
4. After a suspected escalation, run `id` again and record the effective UID/groups. A new shell alone does not prove higher privileges.
5. Continue to [[82 - Linux Root|PWK 82]] for a kernel-specific example and use the platform cheat sheet for systematic enumeration.

## Commands
**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

PWK 81 is conceptual; `id` below is a supplemental first check, not a command shown in this clip.

```bash
# Record the current account and group memberships before escalation.
id
```

Use the same command after a lab attempt to verify whether effective privileges changed. Continue with the Linux privilege escalation cheat sheet for the appropriate host-specific enumeration sequence.


## References

- [OffSec BOK](https://help.offsec.com/hc/en-us/articles/38543335188756-OSCP-Body-of-knowledge)
- [Current OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)

[← Powershell Transfers](080%20-%20Powershell%20Transfers%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Linux root →](082%20-%20Linux%20root%20%E2%80%94%20OSCP%20Study%20Summary.md)
