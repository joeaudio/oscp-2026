---
title: "Locating RET — OSCP Study Summary"
clip: pwk-068
tags:
  - oscp/pwk-video
  - oscp/locating-ret
---
# Locating RET — OSCP Study Summary

[← First Stage Shellcode](067%20-%20First%20Stage%20Shellcode%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Generating Shellcode →](069%20-%20Generating%20Shellcode%20%E2%80%94%20OSCP%20Study%20Summary.md)

**Search tags:** #oscp/clip/pwk-068 #oscp/bok/fixing-exploits #oscp/locating-ret

## Contents

- [Summary](#summary)
- [Interpretation](#interpretation)
- [Exam workflow](#exam-workflow)
- [Commands](#commands)
- [References](#references)

## Summary

- Modify and update memory-corruption exploits
- In the isolated Crossfire build (ASLR/DEP disabled), EDB Opcode Searcher finds `0x08134597: jmp esp`; replacing EIP with little-endian bytes `\x97\x45\x13\x08` redirects to the seven-byte stage and then the A buffer.
- For 32-bit x86, place that address in little-endian order: `0x08134597` → bytes `\x97\x45\x13\x08`.
- Replace the EIP marker, break at the candidate, replay the input, and single-step `jmp esp`; execution reaches the seven-byte first stage at ESP, which adjusts EAX past `setup sound ` and jumps to the A buffer.
- A search hit alone is not proof. Verify the instruction and control flow in the debugger; the address, offset 4368, and port 13327 are not reusable outside this lab.

## Interpretation

- Confirm this exact lab executable has no ASLR/DEP before relying on its fixed address; the video’s protections do not describe other builds.
- Use EDB Opcode Searcher for ESP-to-EIP candidates, choose the `jmp esp` entry `0x08134597`, and encode it as `\x97\x45\x13\x08` in the x86 input.
- Break at the candidate, replay, confirm ESP points to the stage, then step over `jmp esp`, `add eax,12`, and `jmp eax`; the video reaches the A buffer.
- Only after this redirect is verified should shellcode replace the A region; keep the total buffer length constant. This clip does not demonstrate a shell.

## Exam workflow

1. In the isolated Crossfire lab, confirm EIP control and the exact binary’s protections; the video reports ASLR and DEP disabled.
2. In EDB Opcode Searcher, search for an instruction that redirects ESP to EIP. Verify the selected candidate is `jmp esp` at `0x08134597`.
3. Encode that 32-bit address as `97 45 13 08` and replace the four-byte EIP marker in the local PoC.
4. Set a breakpoint at the candidate, restart the service in EDB, and replay. Confirm the breakpoint is reached and ESP points to the seven-byte stage.
5. Step through `jmp esp`, `add eax,12`, and `jmp eax`; confirm execution reaches the A buffer. The video ends before adding shellcode; continue to PWK 69 only after this redirect is verified.

## Commands
**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

Use these source-backed examples at the matching workflow stage. Replace lab-specific values with authorized inputs; check tool restrictions before exam use.

### Start Crossfire and replay the loopback redirect (isolated lab only)

```bash
edb --run /usr/games/crossfire/bin/crossfire
python2 "/home/kali/Documents/Obsidian Vault/OSCP Notes/PEN-200/08 - Linux BO Example/68 - Locating RET/scripts/pwk-068-crossfire-ret-lab.py"
```

The saved helper sends the lab’s fixed return address and stage to `127.0.0.1:13327`; use only with the isolated course binary. EDB/Opcode Searcher is not named in the Exam Guide. The selected address is not portable.


## References

- [OSCP Body of Knowledge](https://help.offsec.com/hc/en-us/articles/38543335188756-OSCP-Body-of-knowledge)
- [Current OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)

[← First Stage Shellcode](067%20-%20First%20Stage%20Shellcode%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Generating Shellcode →](069%20-%20Generating%20Shellcode%20%E2%80%94%20OSCP%20Study%20Summary.md)
