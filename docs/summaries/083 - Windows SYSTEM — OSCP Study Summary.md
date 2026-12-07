---
title: "Windows SYSTEM — OSCP Study Summary"
clip: pwk-083
tags:
  - oscp/pwk-video
  - oscp/windows-system
---
# Windows SYSTEM — OSCP Study Summary

[← Linux root](082%20-%20Linux%20root%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Windows Weak Services →](084%20-%20Windows%20Weak%20Services%20%E2%80%94%20OSCP%20Study%20Summary.md)

**Search tags:** #oscp/clip/pwk-083 #oscp/bok/windows-privilege-escalation #oscp/windows-system

## Contents

- [Summary](#summary)
- [Interpretation](#interpretation)
- [Exam workflow](#exam-workflow)
- [Commands](#commands)
- [References](#references)

## Summary

- Match an exploit’s supported operating system and architecture before considering execution. MS11-080 targets 32-bit Windows XP/Server 2003 through a vulnerable AFD kernel driver; it is a historical lab example, not a modern Windows recipe.
- Establish the starting account, review the exploit source, and verify the target matches its prerequisites. Python availability affects whether this script can run directly; packaging it does not make it safer or more applicable.
- In the lab, `ms11-080.exe -o 2K3` selects the exploit’s Windows Server 2003 mode and returns a SYSTEM shell. Verify the result with `whoami`; do not infer elevation from the process launching.
- The CVE, target OS, exploit binary, and mode flag are lab-only. Use current target evidence and permitted methods in an exam.

## Interpretation

- A kernel exploit is useful only if its vulnerable driver, OS release, architecture, and exploit option match. A related product name or old version label is not enough.
- PyInstaller packages Python code into an executable but does not remove the need to review the exploit or confirm compatibility. The video’s packaging command was not reliably readable, so do not reconstruct it from memory.
- `whoami` showing `nt authority\\system` is direct evidence of SYSTEM in this lab. Repeat a privilege check after any attempt.

## Exam workflow

1. Identify Windows version, architecture, and current user; compare them with the exploit’s XP/Server 2003 and 32-bit requirements.
2. Inspect the source and confirm the target matches the vulnerable AFD.sys configuration before transferring or packaging it.
3. If Python is absent, consider packaging only in the historical disposable lab; do not guess the PyInstaller command because the screen extract is not legible enough.
4. In the isolated matching lab, run the exploit with its documented OS mode (`-o 2K3` for the lesson’s Server 2003 VM).
5. Run `whoami` and verify `nt authority\\system`. Stop if the target OS/architecture differs or the expected proof is absent.

## Commands
**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

Check the current account before and after an authorized lab attempt:

```cmd
whoami
```

**Historical XP/Server 2003 lab only:** the lesson’s packaged exploit is invoked with its Server 2003 mode, then the returned shell is checked:

```cmd
ms11-080.exe -o 2K3
whoami
```

Expected lab proof is `nt authority\\system`. The PyInstaller packaging command was not legible enough to reproduce. Do not run this obsolete exploit against modern or unrelated systems.


## References

- [OffSec BOK](https://help.offsec.com/hc/en-us/articles/38543335188756-OSCP-Body-of-knowledge)
- [Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)
- [Microsoft CVE-2011-2005 reference](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2011-2005)
- [Current OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)

[← Linux root](082%20-%20Linux%20root%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Windows Weak Services →](084%20-%20Windows%20Weak%20Services%20%E2%80%94%20OSCP%20Study%20Summary.md)
