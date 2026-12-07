---
title: "Crash Replication — OSCP Study Summary"
clip: pwk-057
tags:
  - oscp/pwk-video
  - oscp/crash-replication
---
# Crash Replication — OSCP Study Summary

[← Fuzzing](056%20-%20Fuzzing%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Controlling EIP (058) →](058%20-%20Controlling%20EIP%20%E2%80%94%20OSCP%20Study%20Summary.md)

**Search tags:** #oscp/clip/pwk-057 #oscp/bok/fixing-exploits #oscp/crash-replication

## Contents

- [Summary](#summary)
- [Interpretation](#interpretation)
- [Exam workflow](#exam-workflow)
- [Commands](#commands)
- [References](#references)

## Summary

- After PWK 56 finds a crash near 2,700 bytes, replace the length sweep with one fixed 2,700-byte `PASS` payload and reattach Immunity to confirm the same exception and EIP overwrite.
- Reattach/resume Immunity Debugger and confirm the exception and EIP overwrite recur. This makes the test repeatable; it still does not identify the exact EIP offset.
- The length and register result belong to the course SLMail 5.5 lab. Keep the crash-replay helper in an isolated lab and follow the current exam rules.

## Interpretation

- Fixing the input length removes the fuzzer’s changing variable, so debugger changes can be attributed to the next controlled edit.
- Confirm the process raises the same exception and EIP again; a helper’s “sent” message alone proves only that bytes were sent.
- Repeatability is a prerequisite for offset measurement, not the measurement itself. The 2,700-byte value is specific to this lab.

## Exam workflow

1. Start the isolated SLMail 5.5 service and attach Immunity Debugger to its POP3 process; resume execution so it can accept a connection.
2. Run the fixed-length replay helper once with 2,700 `A` bytes in the POP3 `PASS` field.
3. In Immunity, confirm the access violation and that EIP is overwritten by `0x41414141`, as in the clip. Record the exact build and input length.
4. Repeat the same test once to verify the failure is reproducible. Do not infer an exact offset; the next step is a unique pattern in PWK 58.

## Commands
**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

Use these source-backed examples at the matching workflow stage. Replace lab-specific values with authorized inputs; check tool restrictions before exam use.

### Replay one fixed 2,700-byte PASS value

```bash
python3 "/home/kali/Documents/Obsidian Vault/OSCP Notes/PEN-200/07 - Windows BO Example/57 - Crash Replication/scripts/pwk-057-replay-lab.py" 192.0.2.50 --length 2700
```

**Isolated lab only:** replace `192.0.2.50` with the lab host. The helper sends one 2,700-byte `A` buffer to POP3/110. Confirm the exception and EIP in Immunity; command output alone is not crash evidence. The length is specific to this SLMail build.


## References

- [BOK](https://help.offsec.com/hc/en-us/articles/38543335188756-OSCP-Body-of-knowledge)
- [Current OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)

[← Fuzzing](056%20-%20Fuzzing%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Controlling EIP (058) →](058%20-%20Controlling%20EIP%20%E2%80%94%20OSCP%20Study%20Summary.md)
