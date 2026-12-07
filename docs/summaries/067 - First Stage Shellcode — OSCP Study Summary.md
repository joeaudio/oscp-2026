---
title: "First Stage Shellcode — OSCP Study Summary"
clip: pwk-067
tags:
  - oscp/pwk-video
  - oscp/first-stage-shellcode
---
# First Stage Shellcode — OSCP Study Summary

[← Locating Space](066%20-%20Locating%20Space%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Locating RET →](068%20-%20Locating%20RET%20%E2%80%94%20OSCP%20Study%20Summary.md)

**Search tags:** #oscp/clip/pwk-067 #oscp/bok/fixing-exploits #oscp/first-stage-shellcode

## Contents

- [Summary](#summary)
- [Interpretation](#interpretation)
- [Exam workflow](#exam-workflow)
- [Commands](#commands)
- [References](#references)

## Summary

- Modify and update memory-corruption exploits
- The seven bytes at ESP fit `add eax,12` (`83 C0 0C`) + `jmp eax` (`FF E0`) + two NOPs (`90 90`); this advances EAX past the 12-byte request prefix into the clean `A` region.
- Fill the remaining two bytes with NOPs: `83 C0 0C FF E0 90 90` totals seven bytes and fits the observed ESP space.
- Crossfire’s lab input path rejects `00`, `0A`, `0D`, and `20`; confirm these opcodes contain none of them. This clip edits the PoC but does not run it, so execution is not yet verified.
- The register offsets, opcodes, available space, and bad-byte list are specific to this Crossfire lab.

## Interpretation

- The request prefix places EAX at `setup sound `; adding decimal 12 (`0x0c`) advances it to the first controlled `A`, then `jmp eax` transfers execution there.
- NASM shell encodes the sequence as `83 C0 0C FF E0`: three bytes for `add eax,12` and two for `jmp eax`. Two `90` NOP bytes fill the seven-byte ESP area exactly.
- Check the complete stage against the lab bad-byte list (`00`, `0A`, `0D`, `20`) before sending. The clip shows the edit, not the debugger result; verify execution in the following lesson.
- Keep the 12-byte arithmetic and seven-byte stage tied to this request format/build; recalculate for any different target.

## Exam workflow

1. In the isolated Crossfire lab, begin with the seven trailing bytes ESP reaches and the measured EAX pointer at the start of `setup sound `.
2. In NASM shell, assemble `add eax,12` and `jmp eax`; confirm the output is `83 C0 0C` and `FF E0` (five bytes total).
3. Replace the seven `C` bytes with those five opcode bytes and two `90` NOPs. Check that the sequence contains none of the path’s bad bytes: `00`, `0A`, `0D`, `20`.
4. The clip ends after editing. In the next lab step, run the PoC under EDB and verify EAX advances past the command text and execution reaches the `A` buffer before claiming the stage works.

## Commands
**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

The video uses the NASM shell to translate the two instructions, then edits the Python 2 Crossfire PoC. The commands below reproduce that lab edit; **the clip does not run the modified PoC**, so no successful execution is claimed.

```bash
ruby /usr/share/metasploit-framework/tools/nasm_shell.rb
```

At the NASM prompt, enter `add eax,12` and `jmp eax`; expect `83C00C` and `FFE0`. The edited helper is available at:

```bash
python2 "/home/kali/Documents/Obsidian Vault/OSCP Notes/PEN-200/08 - Linux BO Example/67 - First Stage Shellcode/scripts/pwk-067-crossfire-first-stage-lab.py"
```

This sends the unverified first-stage buffer only to `127.0.0.1:13327`; use it solely with the isolated Crossfire lab, then inspect EIP/EAX/ESP in EDB.


## References

- [OffSec BOK](https://help.offsec.com/hc/en-us/articles/38543335188756-OSCP-Body-of-knowledge)
- [Current OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)

[← Locating Space](066%20-%20Locating%20Space%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Locating RET →](068%20-%20Locating%20RET%20%E2%80%94%20OSCP%20Study%20Summary.md)
