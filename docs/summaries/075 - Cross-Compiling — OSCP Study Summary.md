---
title: "Cross-Compiling — OSCP Study Summary"
clip: pwk-075
tags:
  - oscp/pwk-video
  - oscp/cross-compiling
---
# Cross-Compiling — OSCP Study Summary

[← Fixing Exploits 2](074%20-%20Fixing%20Exploits%202%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [File Transfers →](076%20-%20File%20Transfers%20%E2%80%94%20Limited%20Shell%20Constraints.md)

**Search tags:** #oscp/clip/pwk-075 #oscp/bok/fixing-exploits #oscp/cross-compiling

## Contents

- [Summary](#summary)
- [Interpretation](#interpretation)
- [Exam workflow](#exam-workflow)
- [Commands](#commands)
- [References](#references)

## Summary

- Cross-compile reviewed Windows C code from Kali with a Windows-targeting MinGW compiler; link Winsock with `-lws2_32` when the source uses its socket functions.
- The lesson’s first build fails on unresolved Winsock symbols; adding the library produces `slmail-windows.exe`, which `file` identifies as PE32 Intel 80386.
- Link success is not exploit success: inspect compiler warnings, verify the executable architecture, and test only in a matching isolated lab.
- Wine runs a Windows executable locally on Kali but does not prove compatibility with a remote target. The SLmail address, source, callback, and port are lab-only.

## Interpretation

- The `-lws2_32` linker option resolves the Windows Sockets functions used in this source; put it on the compiler command line when those symbols are otherwise unresolved.
- `file` confirms the output container/architecture, not whether exploit offsets, payload, or target assumptions are correct.
- Wine is a local compatibility layer used in the demo. A successful Wine launch is not a substitute for testing the intended Windows target in an authorized lab.

## Exam workflow

1. Confirm the target OS and architecture, then inspect the source and identify Windows-specific API calls and required libraries.
2. Use an installed cross-compiler for the measured architecture and build a reviewed copy with required libraries linked.
3. Read all compiler warnings/errors. Resolve missing symbols with the correct library; do not ignore type or architecture warnings.
4. Run `file` on the output and verify it is the expected Windows PE architecture.
5. If needed, use Wine to test basic local program behavior. Exploit testing belongs in an isolated matching lab; verify the listener, target connection, and resulting shell separately.

## Commands
**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

```bash
# Current MinGW-w64 example for a 32-bit Windows target; requires the
# compiler to be installed. Source and output names are local examples.
i686-w64-mingw32-gcc 646-fixed.c -lws2_32 -o slmail-windows.exe
file slmail-windows.exe

# Isolated SLmail lab only: run locally with Wine if the lab workflow needs it.
# Start this listener in another terminal before launching the reverse-shell lab exploit.
nc -lvnp 443
wine slmail-windows.exe 192.0.2.18
```

- `-lws2_32` links Winsock; `file` should report a PE executable matching the target architecture. Review warnings even when compilation succeeds.
- The compiler command uses a Windows-targeted lab source; SLmail, its address, output name, and exploit contents are not general-purpose exam values.
- Wine execution and exploit testing are supplemental lab steps. Use only within the authorized lab and check current exam rules before using any tool or exploit technique.


## References

- [OffSec BOK](https://help.offsec.com/hc/en-us/articles/38543335188756-OSCP-Body-of-knowledge)
- [Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)
- [Current OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)

[← Fixing Exploits 2](074%20-%20Fixing%20Exploits%202%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [File Transfers →](076%20-%20File%20Transfers%20%E2%80%94%20Limited%20Shell%20Constraints.md)
