---
title: "Introducing Mona — OSCP Study Summary"
clip: pwk-062
tags:
  - oscp/pwk-video
  - oscp/introducing-mona
---
# Introducing Mona — OSCP Study Summary

[← Redirecting Execution](061%20-%20Redirecting%20Execution%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Shellcode Payload →](063%20-%20Shellcode%20Payload%20%E2%80%94%20OSCP%20Study%20Summary.md)

**Search tags:** #oscp/clip/pwk-062 #oscp/bok/fixing-exploits #oscp/introducing-mona

## Contents

- [Summary](#summary)
- [Interpretation](#interpretation)
- [Exam workflow](#exam-workflow)
- [Commands](#commands)
- [References](#references)

## Summary

- Modify and update memory-corruption exploits
- Inventory loaded DLLs with `!mona modules`; prefer a module whose base remains stable and whose protections permit the redirect. In this lab, `slmfc.dll` has ASLR/DEP disabled.
- The video converts `JMP ESP` to opcode `FFE4`, searches `slmfc.dll` with Mona, verifies candidate `0x5F4A358F`, and replaces the EIP marker with little-endian bytes `8F 35 4A 5F`.
- The chosen lab address is `0x5F4A358F`; for 32-bit x86 input its bytes are `\x8f\x35\x4a\x5f` (little endian). Reject addresses containing the input path’s bad bytes.
- Break at the chosen instruction, verify ESP points to the controlled buffer, and single-step to confirm redirection. All address/protection results are SLmail-lab-specific; Mona/Immunity are not named exam tools.

## Interpretation

- Check module rebasing/ASLR and memory-protection properties before searching; an address that moves between runs is not a reliable return target.
- NASM shell maps `JMP ESP` to bytes `FF E4`; `!mona find -s "\\xff\\xe4" -m slmfc.dll` searches that byte sequence in the selected lab DLL.
- Disassemble any returned address and confirm the instruction. The video uses `0x5F4A358F`, encoded in the payload as bytes `8F 35 4A 5F`; little-endian ordering is specific to the 32-bit x86 target.
- Break at the chosen instruction and step it. Confirm ESP points into the input and execution lands in that buffer before claiming the redirect works.
- Never reuse the lab address or its module assumptions on another target.

## Exam workflow

1. In the isolated SLmail lab, inventory modules with `!mona modules`; select one that is stable and meets the target’s protection requirements.
2. Convert `JMP ESP` to opcode `FFE4` using the displayed NASM shell, then search that opcode in the chosen module with Mona.
3. Reject any candidate address containing a known bad byte. Navigate to the address and disassemble it to confirm the instruction is exactly `JMP ESP`.
4. Replace the four-byte EIP marker in the lab input with that address in x86 little-endian byte order.
5. Set a breakpoint at the instruction, replay the input, confirm the breakpoint and ESP location, then single-step and verify execution enters the buffer. Continue to PWK 63 only after this control-flow check succeeds.

## Commands
**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

Use these source-backed examples at the matching workflow stage. Replace lab-specific values with authorized inputs; check tool restrictions before exam use.

### Mona module inventory and JMP ESP search (isolated SLmail lab)

```text
!mona modules
ruby /usr/share/metasploit-framework/tools/nasm_shell.rb
# At the NASM shell prompt, enter: JMP ESP  (expected opcode: FFE4)
!mona find -s "\xff\xe4" -m slmfc.dll
```

These are Immunity/Mona console commands, not Bash commands. Verify the returned candidate in the debugger. The module, address `0x5F4A358F`, and protections are specific to the course binary; Mona/Immunity are not named in the current Exam Guide.


## References

- [OffSec BOK](https://help.offsec.com/hc/en-us/articles/38543335188756-OSCP-Body-of-knowledge)
- [Current OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)

[← Redirecting Execution](061%20-%20Redirecting%20Execution%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Shellcode Payload →](063%20-%20Shellcode%20Payload%20%E2%80%94%20OSCP%20Study%20Summary.md)
