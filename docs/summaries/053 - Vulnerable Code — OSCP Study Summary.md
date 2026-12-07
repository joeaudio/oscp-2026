---
title: "Vulnerable Code — OSCP Study Summary"
clip: pwk-053
tags:
  - oscp/pwk-video
  - oscp/vulnerable-code
---
# Vulnerable Code — OSCP Study Summary

[← Buffer Overflows](052%20-%20Buffer%20Overflows%20%E2%80%94%20Stack%20Memory%20and%20Input%20Corruption.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Stack Overflow →](054%20-%20Stack%20Overflow%20%E2%80%94%20OSCP%20Study%20Summary.md)

**Search tags:** #oscp/clip/pwk-053 #oscp/bok/fixing-exploits #oscp/vulnerable-code

## Contents

- [Summary](#summary)
- [Interpretation](#interpretation)
- [Exam workflow](#exam-workflow)
- [Commands](#commands)
- [References](#references)

## Summary

- The lab copies command-line input with `strcpy` into a 64-byte buffer: 10 `A`s exit cleanly, while 80 `A`s crash the program; debugger inspection shows return value `0x00401145` stored at stack slot `0x0012FF4C`.
- The lab program allocates `char buffer[64]` and copies `argv[1]` with `strcpy`; because `strcpy` has no destination-length check, 80 `A`s plus the terminating NUL write 17 bytes beyond the array.
- In the Windows 7 lab, 10 `A`s exit normally while 80 `A`s crash the program. This demonstrates a length-dependent overwrite in that binary, not a working exploit.
- EIP is the current instruction address and ESP tracks the stack; the normal return value `0x00401145` is stored at stack location `0x0012FF4C`. These are different address roles and are specific to this lab run.

## Interpretation

- The vulnerable operation is the unchecked copy into a 64-byte destination. The argument-count check only verifies that input exists; it does not limit its length.
- Compare the 10-byte and 80-byte inputs in the same lab build. The change from clean exit to crash shows input-dependent corruption; it does not establish a reusable offset.
- At the call site, the function’s intended return value is `0x00401145`; the debugger shows it stored at `0x0012FF4C`. Do not confuse the value being returned with the memory address of its stack slot.
- Record ESP/EIP and stack evidence before making exploitability claims. Re-measure every different executable/build; never reuse the lab addresses.

## Exam workflow

1. In the isolated Windows 7 course lab, inspect the source: `buffer` is 64 bytes and `strcpy` copies the command-line argument without a length bound.
2. Run the provided `vuln.exe` with 10 `A`s, then with 80 `A`s. Record clean exit versus crash; keep the executable and OS build fixed for the comparison.
3. Load that same binary in OllyDbg. Set a breakpoint at the `main` call with **F2**, run to it, and step into the call with **F7**.
4. Record the expected return value `0x00401145` and its stack storage address `0x0012FF4C`; check the register pane (EIP/ESP) and stack view to understand where they appear.
5. Treat this clip as the pre-overwrite baseline. PWK 54 follows the same test through the copy and shows the corrupted return value; do not reuse these addresses for another build.

## Commands
**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

This lesson demonstrates a Windows lab executable and OllyDbg GUI, not a copyable shell command. The useful actions are **F2** (set breakpoint) and **F7** (step into); use them only with the isolated course binary. The demonstrated input comparison is 10 `A`s versus 80 `A`s.


## References

- [“Understand high-level buffer overflow theory”](https://help.offsec.com/hc/en-us/articles/38543335188756-OSCP-Body-of-knowledge)
- [OffSec OSCP+ Body of Knowledge](https://help.offsec.com/hc/en-us/articles/38543335188756-OSCP-Body-of-knowledge)
- [Current OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)

[← Buffer Overflows](052%20-%20Buffer%20Overflows%20%E2%80%94%20Stack%20Memory%20and%20Input%20Corruption.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Stack Overflow →](054%20-%20Stack%20Overflow%20%E2%80%94%20OSCP%20Study%20Summary.md)
