---
title: "Linux root — OSCP Study Summary"
clip: pwk-082
tags:
  - oscp/pwk-video
  - oscp/linux-root
---
# Linux root — OSCP Study Summary

[← Privilege Escalation](081%20-%20Privilege%20Escalation%20%E2%80%94%20Enumeration%20and%20Approach.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Windows SYSTEM →](083%20-%20Windows%20SYSTEM%20%E2%80%94%20OSCP%20Study%20Summary.md)

**Search tags:** #oscp/clip/pwk-082 #oscp/bok/linux-privilege-escalation #oscp/linux-root

## Contents

- [Summary](#summary)
- [Interpretation](#interpretation)
- [Exam workflow](#exam-workflow)
- [Commands](#commands)
- [References](#references)

## Summary

- [[03 - BOK Objective Study Guide#enumerate-the-system's-kernel-for-known-vulnerabilities,-then-abuse-them-for-privilege-escalation.|Enumerate the system's kernel for known vulnerabilities, then abuse them for privilege escalation.]]
- Collect distribution, kernel, architecture, and current-user evidence before researching a kernel exploit; a version string alone does not prove vulnerability.
- The lesson’s historical **CVE-2012-0056 / Mempodipper** example matches Ubuntu 11.10, kernel `3.0.0-12-generic`, 32-bit x86, and changes `id` from UID 1000 to UID 0 in that lab.
- Inspect the exact source and verify all vulnerability preconditions before compiling. Kernel exploits can crash or destabilize a host; the named CVE and binary are lab-only and must not be copied to a different target.
- Verify the privilege change with `id` after execution; an exploit process starting is not proof of root.

## Interpretation

- The evidence chain is OS release → kernel build/architecture → matching vulnerability conditions → source review → target-compatible build → before/after identity check.
- `file` reporting a 32-bit ELF confirms the build format, not compatibility or exploitability. The target architecture and exploit assumptions must also match.
- A failed kernel exploit may crash the system; prioritize lower-risk privilege-escalation checks and only test a kernel candidate in the authorized environment.

## Exam workflow

1. Record initial privileges with `id`; collect distribution, kernel, and architecture using `cat /etc/issue` and `uname -a`.
2. Search for candidates matching the full OS/kernel/architecture tuple. For the course lab only, `searchsploit mempodipper` locates the historical candidate.
3. Read the source and verify its version range and preconditions against the host. Do not rely on the exploit title or kernel version alone.
4. If the match is confirmed and the environment is a disposable authorized lab, compile for the target architecture and verify the result with `file`.
5. Run only in that lab, then use `id` to verify the effective UID. Stop if assumptions do not match or if system stability is a concern.

## Commands
**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

```bash
# Target-side evidence collection. These values identify this lab, not an exploit match.
cat /etc/issue
uname -a
id

# Kali-side local index search for the historical lesson example.
searchsploit mempodipper

# After reviewing a matching source in an isolated lab, build and inspect it.
gcc exploit.c -o exploit
file exploit

# Record the starting identity.
id
```

**Isolated historical lab only:** after source review and a confirmed match, run `./exploit` and then `id`. The course’s CVE-2012-0056 exploit can crash the host; do not use it on an unrelated target. `exploit.c` is the lesson’s local filename, not a supplied universal source file.

```bash
# Isolated historical lab only; run only after verifying source and target match.
./exploit
id
```


## References

- [OffSec BOK](https://help.offsec.com/hc/en-us/articles/38543335188756-OSCP-Body-of-knowledge)
- [OffSec Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)
- [Current OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)

[← Privilege Escalation](081%20-%20Privilege%20Escalation%20%E2%80%94%20Enumeration%20and%20Approach.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Windows SYSTEM →](083%20-%20Windows%20SYSTEM%20%E2%80%94%20OSCP%20Study%20Summary.md)
