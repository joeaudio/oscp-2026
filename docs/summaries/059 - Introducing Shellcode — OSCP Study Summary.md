---
title: "Introducing Shellcode — OSCP Study Summary"
clip: pwk-059
tags:
  - oscp/pwk-video
  - oscp/introducing-shellcode
---
# Introducing Shellcode — OSCP Study Summary

[← Controlling EIP (058)](058%20-%20Controlling%20EIP%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Bad Characters →](060%20-%20Bad%20Characters%20%E2%80%94%20OSCP%20Study%20Summary.md)

**Search tags:** #oscp/clip/pwk-059 #oscp/bok/fixing-exploits #oscp/introducing-shellcode

## Contents

- [Summary](#summary)
- [Interpretation](#interpretation)
- [Exam workflow](#exam-workflow)
- [Commands](#commands)
- [References](#references)

## Summary

- Modify and update memory-corruption exploits
- Keep the 2,606-byte offset and four-byte EIP marker fixed while growing the total POP3 input from 2,700 to 3,500 bytes; usable ESP space grows from about 84 to about 424 bytes.
- At 2,700 bytes, ESP points into the trailing `C` region with about 84 bytes available—too little for the 350–400-byte reverse-shell size estimated in the lesson.
- Extending the buffer to 3,500 bytes preserves EIP=`0x42424242`; the debugger shows ESP in the larger trailing region with about 424 bytes available.
- This is buffer-space planning only: the clip does not insert or execute shellcode. Offset, addresses, and size measurements are specific to the SLMail lab.

## Interpretation

- At the current crash, follow ESP into the dump and identify the trailing `C` bytes; the clip sees only about 84 bytes, less than the payload space it expects to need.
- Increase total input length to 3,500 while keeping `A*2606` and `B*4` unchanged; set the remaining padding to `C*(3500-2606-4)` (890 bytes).
- Resend to the same lab build and confirm EIP remains `0x42424242`, then follow ESP and measure the contiguous usable area; the observed space is about 424 bytes.
- Generate no payload yet. Confirm space and control-flow state first; later steps handle shellcode constraints.

## Exam workflow

1. In the isolated SLMail lab, start the service and attach Immunity Debugger. Begin from the verified offset 2606 and EIP marker `BBBB` established in PWK 58.
2. Build a 3,500-byte test: 2,606 `A`s + 4 `B`s + 890 `C`s; send it in the POP3 `PASS` field.
3. Confirm EIP remains `0x42424242`. Follow ESP in the dump and count the contiguous trailing bytes available at that location; the video measures about 424 bytes.
4. Record the input length and debugger evidence. Do not treat the estimated shellcode size or this stack space as universal; no shellcode is generated in this clip.

## Commands
**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

Use these source-backed examples at the matching workflow stage. Replace lab-specific values with authorized inputs; check tool restrictions before exam use.

### Extend the controlled lab buffer to 3,500 bytes

```bash
python3 -c 'import sys; sys.stdout.buffer.write(b"A"*2606 + b"B"*4 + b"C"*(3500-2606-4))' > payload.bin
python3 "/home/kali/Documents/Obsidian Vault/OSCP Notes/PEN-200/07 - Windows BO Example/59 - Introducing Shellcode/scripts/pwk-059-pop3-buffer-lab.py" 192.0.2.50 --pattern-file payload.bin
```

This is **isolated lab only**; replace `192.0.2.50` with the SLMail host. The input preserves the lab’s offset/marker and adds trailing space. Verify EIP and ESP in Immunity; this command sends no shellcode. The accompanying `msfvenom` mention is context for a later lesson, not a command demonstrated here.


## References

- [OffSec BOK](https://help.offsec.com/hc/en-us/articles/38543335188756-OSCP-Body-of-knowledge)
- [current Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)
- [Current OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)

[← Controlling EIP (058)](058%20-%20Controlling%20EIP%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Bad Characters →](060%20-%20Bad%20Characters%20%E2%80%94%20OSCP%20Study%20Summary.md)
