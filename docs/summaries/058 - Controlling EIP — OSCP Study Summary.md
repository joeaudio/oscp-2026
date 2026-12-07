---
title: "Controlling EIP — OSCP Study Summary"
clip: pwk-058
tags:
  - oscp/pwk-video
  - oscp/controlling-eip
---
# Controlling EIP — OSCP Study Summary

[← Crash Replication](057%20-%20Crash%20Replication%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Introducing Shellcode →](059%20-%20Introducing%20Shellcode%20%E2%80%94%20OSCP%20Study%20Summary.md)

**Search tags:** #oscp/clip/pwk-058 #oscp/bok/fixing-exploits #oscp/controlling-eip

## Contents

- [Summary](#summary)
- [Interpretation](#interpretation)
- [Exam workflow](#exam-workflow)
- [Commands](#commands)
- [References](#references)

## Summary

- Replace repeated `A`s with a unique 2,700-byte pattern; EIP becomes `0x39694438`, `msf-pattern_offset` returns offset 2606, and `2606 A + 4 B + 90 C` verifies control with EIP=`0x42424242`.
- In this SLMail lab, EIP shows `0x39694438`; `msf-pattern_offset` maps it to offset **2606**. Verify with `2,606 A + 4 B + 90 C`; EIP becomes `0x42424242`.
- This proves EIP control only for this binary/build and input path. Recreate the pattern and recalculate for any other target; these values are lab-only.
- **Exam focus:** understand the offset method and adapt known exploit code as required by the objective; these legacy SLMail tools/values are not exam commands.

## Interpretation

- The unique pattern identifies which input bytes replaced EIP; `msf-pattern_offset` maps the observed value to its position in the pattern.
- Offset `2606` means 2,606 input bytes precede EIP; the next four bytes overwrite it. The remaining 90 `C`s preserve the total 2,700-byte test length.
- EIP=`0x42424242` confirms the marker occupies EIP in this SLMail lab. The pattern value, offset, and marker do not transfer to another executable.
- Recalculate and verify the offset for every binary/input path; prioritize the OSCP objective’s exploit review/adaptation over memorizing this historical lab sequence.

## Exam workflow

1. In the isolated SLMail lab, generate a 2,700-byte unique pattern and send it in the POP3 `PASS` field with the course helper.
2. When Immunity stops on the exception, read the four EIP bytes. The video reports `0x39694438` (bytes `39 69 44 38`).
3. Query the pattern-offset tool with that value; the lab reports offset **2606**.
4. Generate a 2,700-byte verification buffer: 2,606 `A`s, 4 `B`s, and 90 `C`s. Send it to the same build and confirm EIP=`0x42424242` in Immunity.
5. Record the target build, pattern, offset, and debugger evidence. Never reuse the offset for another binary.

## Commands
**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

Use these source-backed examples at the matching workflow stage. Replace lab-specific values with authorized inputs; check tool restrictions before exam use.

### Generate, locate, and verify the pattern offset

```bash
msf-pattern_create -l 2700 > pattern.txt
python3 "/home/kali/Documents/Obsidian Vault/OSCP Notes/PEN-200/07 - Windows BO Example/58 - Controlling EIP/scripts/pwk-058-pattern-lab.py" 192.0.2.50 --pattern-file pattern.txt
msf-pattern_offset -q 0x39694438
python3 -c 'print("A"*2606 + "B"*4 + "C"*90, end="")' > marker.txt
python3 "/home/kali/Documents/Obsidian Vault/OSCP Notes/PEN-200/07 - Windows BO Example/58 - Controlling EIP/scripts/pwk-058-pattern-lab.py" 192.0.2.50 --pattern-file marker.txt
```

**Isolated lab only:** replace `192.0.2.50` with the SLMail host. The pattern, EIP value, offset 2606, and marker belong to this build; verify the marker in Immunity and do not transfer these values to another target or use them as exam answers.


## References

- [BOK](https://help.offsec.com/hc/en-us/articles/38543335188756-OSCP-Body-of-knowledge)
- [OffSec BOK](https://help.offsec.com/hc/en-us/articles/38543335188756-OSCP-Body-of-knowledge)
- [Current OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)

[← Crash Replication](057%20-%20Crash%20Replication%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Introducing Shellcode →](059%20-%20Introducing%20Shellcode%20%E2%80%94%20OSCP%20Study%20Summary.md)
