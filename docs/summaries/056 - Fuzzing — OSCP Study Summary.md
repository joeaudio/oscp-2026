---
title: "Fuzzing — OSCP Study Summary"
clip: pwk-056
tags:
  - oscp/pwk-video
  - oscp/fuzzing
---
# Fuzzing — OSCP Study Summary

[← Windows Buffer Overflow](055%20-%20Windows%20Buffer%20Overflow%20%E2%80%94%20Source%20Review%20and%20Fuzzing.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Crash Replication →](057%20-%20Crash%20Replication%20%E2%80%94%20OSCP%20Study%20Summary.md)

**Search tags:** #oscp/clip/pwk-056 #oscp/bok/fixing-exploits #oscp/fuzzing

## Contents

- [Summary](#summary)
- [Interpretation](#interpretation)
- [Exam workflow](#exam-workflow)
- [Commands](#commands)
- [References](#references)

## Summary

- In the isolated SLMail 5.5 lab, the fuzzer sends POP3 `PASS` values starting at 100 `A`s and adding 200 per attempt; Immunity Debugger reports an exception near 2,700 bytes.
- At the crash, EIP and EBP contain user input and ESP points into more of the input buffer. This confirms memory corruption in that lab run, not a measured offset or code execution.
- Save the exact payload and repeat the crash before changing one variable. The 2,700-byte threshold is specific to this SLMail build and must not be reused for another service/binary.
- **Exam boundary:** this SLMail fuzzer is a lab exercise, not a named exam task. Focus on the BOK’s high-level theory and exploit modification; use permitted tools and the current Exam Guide.

## Interpretation

- The test asks how the POP3 password field responds as input length increases; the loop does not prove which byte reaches EIP.
- Near 2,700 bytes, the debugger shows EBP/EIP overwritten and ESP pointing at input. A crash plus changed registers is evidence to investigate, not proof of reliable control or execution.
- Keep the target service isolated, capture the exact attempted length and debugger state, then reproduce the same result before beginning offset analysis.

## Exam workflow

1. In an isolated Windows lab, start SLMail 5.5 and attach Immunity Debugger to its POP3 process; let the service run before sending tests.
2. Run the included Python 3 helper against that lab host, sweeping lengths from 100 through 2,900 in 200-byte steps. The script sends each payload in the POP3 `PASS` field.
3. When Immunity reports an exception (about 2,700 bytes in the video), record EIP, EBP, ESP, and the exact attempted length. Confirm the stack dump contains input bytes.
4. Repeat the same test to confirm the fault, then save the input and debugger evidence. Do not call the result an offset or a working exploit; PWK 57 fixes the input for replay.

## Commands
**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

Use these source-backed examples at the matching workflow stage. Replace lab-specific values with authorized inputs; check tool restrictions before exam use.

### Sweep POP3 PASS lengths in the isolated SLMail lab

```bash
python3 "/home/kali/Documents/Obsidian Vault/OSCP Notes/PEN-200/07 - Windows BO Example/56 - Fuzzing/scripts/pwk-056-fuzz-lab.py" 192.0.2.50 --sweep 100 2900 200
```

Use this **isolated lab-only** command with the lab host substituted for `192.0.2.50`. `--sweep 100 2900 200` sends 100, 300, …, 2,900 `A` bytes to POP3/110; it is not an exam-tool recommendation. The helper’s “sent” output does not prove the target crashed—confirm that in Immunity.


## References

- [BOK](https://help.offsec.com/hc/en-us/articles/38543335188756-OSCP-Body-of-knowledge)
- [current exam guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)
- [Current OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)

[← Windows Buffer Overflow](055%20-%20Windows%20Buffer%20Overflow%20%E2%80%94%20Source%20Review%20and%20Fuzzing.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Crash Replication →](057%20-%20Crash%20Replication%20%E2%80%94%20OSCP%20Study%20Summary.md)
