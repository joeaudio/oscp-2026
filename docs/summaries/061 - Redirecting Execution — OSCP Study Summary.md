---
title: "Redirecting Execution — OSCP Study Summary"
clip: pwk-061
tags:
  - oscp/pwk-video
  - oscp/redirecting-execution
---
# Redirecting Execution — OSCP Study Summary

[← Bad Characters](060%20-%20Bad%20Characters%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Introducing Mona →](062%20-%20Introducing%20Mona%20%E2%80%94%20OSCP%20Study%20Summary.md)

**Search tags:** #oscp/clip/pwk-061 #oscp/bok/fixing-exploits #oscp/redirecting-execution

## Contents

- [Summary](#summary)
- [Interpretation](#interpretation)
- [Exam workflow](#exam-workflow)
- [Commands](#commands)
- [References](#references)

## Summary

- Repeated crashes show ESP at different stack addresses; the clip rejects hard-coding ESP and explains using a suitable `JMP ESP` instruction to reach the current buffer.
- A `JMP ESP` instruction in a suitable loaded module can redirect EIP to the current ESP value at runtime, avoiding a fixed stack pointer address.
- The instruction address is useful only if the module address is stable under the target’s protections and its memory is executable; verify those properties for that exact process.
- This clip explains the control-flow choice but does not locate a gadget. The Mona search workflow begins in [PWK 62 — Introducing Mona](062%20-%20Introducing%20Mona%20—%20OSCP%20Study%20Summary.md).

## Interpretation

- Compare ESP across repeated crashes: changing thread stacks make its raw address unsuitable as a hard-coded EIP value.
- `JMP ESP` is an indirect route: overwrite EIP with the address of the instruction, which transfers execution to the current ESP value where the buffer resides.
- Before relying on a module address, verify it is stable across runs/reboots and that memory protections permit execution; ensure the address bytes survive the input path’s bad-character filtering.
- No gadget address or Mona command is shown here. Use [[62 - Introducing Mona|PWK 62]] for the actual search and validate results against the target process.

## Exam workflow

1. In the same isolated SLMail lab, replay the known 3,500-byte buffer and record EIP and ESP across more than one crash.
2. Confirm EIP remains controlled while ESP’s absolute address varies. Reject hard-coding one observed ESP value.
3. Apply the `JMP ESP` concept: EIP should point to a suitable instruction in a loaded module; that instruction then jumps to the current ESP value.
4. Before choosing an address, verify module stability/ASLR behavior, memory permissions, and that the address bytes survive the input path’s bad-character filtering.
5. This clip provides no gadget-search command or address. Continue to [PWK 62](062%20-%20Introducing%20Mona%20—%20OSCP%20Study%20Summary.md) for the search procedure; revalidate every address.

## Commands
**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

Use these source-backed examples at the matching workflow stage. Replace lab-specific values with authorized inputs; check tool restrictions before exam use.

### Replay the controlled buffer to compare registers in the lab

```bash
python3 -c 'import sys; sys.stdout.buffer.write(b"A"*2606 + b"B"*4 + b"C"*(3500-2606-4))' > payload.bin
python3 "/home/kali/Documents/Obsidian Vault/OSCP Notes/PEN-200/07 - Windows BO Example/61 - Redirecting Execution/scripts/pwk-061-pop3-state-lab.py" 192.0.2.50 --pattern-file payload.bin
```

The `B` marker tests EIP; trailing `C`s make the ESP-referenced buffer visible. This only recreates lab state and does not locate or execute a `JMP ESP` address. **Isolated lab only:** replace `192.0.2.50` with the SLMail host.


## References

- [OffSec BOK](https://help.offsec.com/hc/en-us/articles/38543335188756-OSCP-Body-of-knowledge)
- [Current OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)

[← Bad Characters](060%20-%20Bad%20Characters%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Introducing Mona →](062%20-%20Introducing%20Mona%20%E2%80%94%20OSCP%20Study%20Summary.md)
