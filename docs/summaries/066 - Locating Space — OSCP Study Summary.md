---
title: "Locating Space — OSCP Study Summary"
clip: pwk-066
tags:
  - oscp/pwk-video
  - oscp/locating-space
---
# Locating Space — OSCP Study Summary

[← Controlling EIP (065)](065%20-%20Controlling%20EIP%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [First Stage Shellcode →](067%20-%20First%20Stage%20Shellcode%20%E2%80%94%20OSCP%20Study%20Summary.md)

**Search tags:** #oscp/clip/pwk-066 #oscp/bok/fixing-exploits #oscp/locating-space

## Contents

- [Summary](#summary)
- [Interpretation](#interpretation)
- [Exam workflow](#exam-workflow)
- [Commands](#commands)
- [References](#references)

## Summary

- Understand high-level buffer-overflow theory
- At the controlled Crossfire crash, EAX points to the request start, including its 12-byte `setup sound ` prefix, while ESP points to the final seven `C` bytes.
- Disassembly shows that the request text before the `A` region decodes as conditional jumps, so jumping directly to EAX would execute unintended bytes before reaching controlled padding.
- Other inspected registers are invalid; extending the request changes the crash instead of creating a larger usable stack region. The seven-byte ESP space is the constraint carried into PWK 67.
- Register addresses and buffer behavior are specific to this local Crossfire build.

## Interpretation

- EAX points into the request prefix; the visible `setup sound ` occupies 12 bytes, so the first clean `A` is at EAX+12. Disassembly—not merely a pointer match—shows why EAX is unsafe as a direct landing point.
- ESP points to only the final seven `C`s. The clip’s attempt to lengthen input changes the crash behavior, so do not assume a larger request creates more usable space.
- The next step is a short first-stage instruction sequence that fits inside those seven verified bytes; all registers/addresses are Crossfire-lab-specific.

## Exam workflow

1. In the isolated Crossfire lab, replay the known crash input and inspect EAX, ESP, and the other registers in EDB.
2. Follow EAX into the memory dump and disassemble the bytes: it begins at the request text, with `setup sound ` before the clean `A` region. Do not jump directly into that prefix.
3. Follow ESP into the dump; it points to the seven trailing `C`s, the only small region identified for a first stage.
4. Do not increase the input length expecting more space; the video observes a different crash. Continue to PWK 67 to fit a measured five-byte stage plus two NOPs into the existing seven bytes.

## Commands
**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

This clip adds no new source command; it replays the previous Crossfire crash and inspects registers in EDB. To reproduce that exact register view in the isolated loopback lab, run the saved Python 2 helper:

```bash
python2 "/home/kali/Documents/Obsidian Vault/OSCP Notes/PEN-200/08 - Linux BO Example/66 - Locating Space/scripts/pwk-066-crossfire-register-lab.py"
```

The helper sends 4,379 `A`s to `127.0.0.1:13327`; inspect EAX/ESP in EDB. It intentionally triggers the vulnerable local service and is not an exam command.


## References

- [OffSec BOK](https://help.offsec.com/hc/en-us/articles/38543335188756-OSCP-Body-of-knowledge)
- [Current OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)

[← Controlling EIP (065)](065%20-%20Controlling%20EIP%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [First Stage Shellcode →](067%20-%20First%20Stage%20Shellcode%20%E2%80%94%20OSCP%20Study%20Summary.md)
