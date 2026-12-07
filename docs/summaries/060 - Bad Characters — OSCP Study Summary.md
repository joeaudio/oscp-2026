---
title: "Bad Characters — OSCP Study Summary"
clip: pwk-060
tags:
  - oscp/pwk-video
  - oscp/bad-characters
---
# Bad Characters — OSCP Study Summary

[← Introducing Shellcode](059%20-%20Introducing%20Shellcode%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Redirecting Execution →](061%20-%20Redirecting%20Execution%20%E2%80%94%20OSCP%20Study%20Summary.md)

**Search tags:** #oscp/clip/pwk-060 #oscp/bok/fixing-exploits #oscp/bad-characters

## Contents

- [Summary](#summary)
- [Interpretation](#interpretation)
- [Exam workflow](#exam-workflow)
- [Commands](#commands)
- [References](#references)

## Summary

- Modify and update memory-corruption exploits
- A bad character is input-path specific: it may terminate a string, delimit a protocol command, or be filtered/changed before reaching the vulnerable buffer.
- In the SLMail POP3 `PASS` test, `0A` truncates the sequence and `0D` is filtered; `00` is excluded as a string terminator. The verified bad-byte list for this lab path is `00`, `0A`, `0D`.
- Compare sent bytes with the debugger’s memory dump; remove a confirmed bad byte and repeat. Re-test every target/input path—this SLMail list is not universal.

## Interpretation

- Start with a controlled buffer that still reaches the intended stack region. Send distinct bytes through the exact POP3 `PASS` path.
- Compare expected bytes with the ESP-referenced dump: `0A` is followed by truncation; after removing `0A`, `0D` is absent/filtered. `00` cannot safely pass through the string-copy path.
- Update the excluded-byte list only when the debugger confirms a byte is changed, missing, or truncating subsequent data; then repeat the same test.
- Exclude `00`, `0A`, and `0D` for this SLMail path only. A different protocol/program can have a different set.

## Exam workflow

1. In the isolated SLMail lab, preserve the known 2,606-byte offset and four-byte EIP marker; append bytes `01` through `FF` to form the test sequence.
2. Send the byte sequence through POP3 `PASS` and inspect the ESP memory dump in Immunity.
3. Observe that `0A` truncates later bytes. Remove `0A`, restart/re-attach as needed, and resend the same sequence.
4. Observe that `0D` is absent/filtered. Keep `00` excluded because it terminates the vulnerable string-copy path.
5. Record `00`, `0A`, and `0D` as this lab’s bad bytes only. Re-run the comparison after each edit and repeat for any different target/input route.

## Commands
**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

Use these source-backed examples at the matching workflow stage. Replace lab-specific values with authorized inputs; check tool restrictions before exam use.

### Test byte handling through the isolated POP3 lab

```bash
python3 -c 'import sys; sys.stdout.buffer.write(bytes(range(1,256)))' > badchars.bin
python3 "/home/kali/Documents/Obsidian Vault/OSCP Notes/PEN-200/07 - Windows BO Example/60 - Bad Characters/scripts/pwk-060-pop3-badchars-lab.py" 192.0.2.50 --pattern-file badchars.bin
```

**Isolated lab only:** replace `192.0.2.50` with the SLMail host. This test sends bytes `01`–`FF`; it intentionally omits `00`, which terminates the vulnerable string-copy path. Confirm truncation/filtering in the debugger; the helper’s send message is not proof of which bytes reached memory.


## References

- [OffSec BOK](https://help.offsec.com/hc/en-us/articles/38543335188756-OSCP-Body-of-knowledge)
- [Current OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)

[← Introducing Shellcode](059%20-%20Introducing%20Shellcode%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Redirecting Execution →](061%20-%20Redirecting%20Execution%20%E2%80%94%20OSCP%20Study%20Summary.md)
