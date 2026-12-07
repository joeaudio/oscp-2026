---
title: "Stack Overflow — OSCP Study Summary"
clip: pwk-054
tags:
  - oscp/pwk-video
  - oscp/stack-overflow
---
# Stack Overflow — OSCP Study Summary

[← Vulnerable Code](053%20-%20Vulnerable%20Code%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Windows Buffer Overflow →](055%20-%20Windows%20Buffer%20Overflow%20%E2%80%94%20Source%20Review%20and%20Fuzzing.md)

**Search tags:** #oscp/clip/pwk-054 #oscp/bok/fixing-exploits #oscp/stack-overflow

## Contents

- [Summary](#summary)
- [Interpretation](#interpretation)
- [Exam workflow](#exam-workflow)
- [Commands](#commands)
- [References](#references)

## Summary

- In the 64-byte-buffer lab, copying 80 `A`s overwrites the saved return value; when the function returns, EIP becomes `0x41414141` and execution crashes.
- Each `A` is byte `0x41`, so four overwritten bytes display as `0x41414141`. This confirms that user data reached the saved return slot in this run.
- The demonstration does not measure an exact offset or redirect execution to a useful location. A crash alone is not a reliable exploit; later work must determine the offset and a controlled destination for the same binary.

## Interpretation

- Follow the sequence in the debugger: the 80-byte copy exceeds the 64-byte local buffer, overwrites adjacent stack data and the saved return value, then the function returns.
- At return, the CPU loads the corrupted value into EIP. `0x41414141` is evidence that the repeated `A` input reached that slot, not an address to use as a payload.
- F7 steps into the copy routine; F8 steps over an instruction. Observe the stack while the copy proceeds, then inspect EIP after the return attempt.
- The exact lab stack slot `0x0012FF4C` and overwrite behavior belong to this process/build. Determine a measured offset and controlled next step separately for any other binary.

## Exam workflow

1. Use the same isolated lab binary and load the 80-`A` argument in OllyDbg, as shown in PWK 53.
2. Continue execution to the vulnerable `strcpy` call. Press **F7** to step into the copy and watch the 80 bytes pass the 64-byte buffer boundary.
3. Locate the saved return slot previously identified at `0x0012FF4C` and observe it being overwritten; press **F8** to step over instructions as the copy and function complete.
4. Inspect EIP after the function returns. In this demonstration it becomes `0x41414141`, so the process attempts to execute at an invalid address and crashes.
5. Record this as control of the saved value in this lab run. Do not claim a reliable exploit until the offset and a controlled next address are independently established.

## Commands
**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

This is a debugger GUI exercise, not a shell-command demonstration. In the isolated course binary, use **F7** to step into the copy and **F8** to step over; inspect the stack slot and EIP after return. The expected lab value is `0x41414141`, not a reusable address.


## References

- [“Understand high-level buffer overflow theory”](https://help.offsec.com/hc/en-us/articles/38543335188756-OSCP-Body-of-knowledge)
- [OffSec OSCP+ Body of Knowledge](https://help.offsec.com/hc/en-us/articles/38543335188756-OSCP-Body-of-knowledge)
- [OSCP Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)
- [Current OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)

[← Vulnerable Code](053%20-%20Vulnerable%20Code%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Windows Buffer Overflow →](055%20-%20Windows%20Buffer%20Overflow%20%E2%80%94%20Source%20Review%20and%20Fuzzing.md)
