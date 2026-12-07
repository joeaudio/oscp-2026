---
title: "Controlling EIP — OSCP Study Summary"
clip: pwk-065
tags:
  - oscp/pwk-video
  - oscp/controlling-eip
---
# Controlling EIP — OSCP Study Summary

[← Linux Buffer Overflow](064%20-%20Linux%20Buffer%20Overflow%20%E2%80%94%20Crossfire%20Lab%20Setup.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Locating Space →](066%20-%20Locating%20Space%20%E2%80%94%20OSCP%20Study%20Summary.md)

**Search tags:** #oscp/clip/pwk-065 #oscp/bok/fixing-exploits #oscp/controlling-eip

## Contents

- [Summary](#summary)
- [Interpretation](#interpretation)
- [Exam workflow](#exam-workflow)
- [Commands](#commands)
- [References](#references)

## Summary

- Understand high-level buffer-overflow theory
- The previously measured Crossfire offset is 4,368 bytes; verify it with `4368 A + 4 B + 7 C = 4,379` bytes total, then observe EIP=`0x42424242`.
- After restarting Crossfire, the debugger shows EIP=`0x42424242`: the four `B`s occupy EIP in this build and input path.
- This proves control of EIP for the local Crossfire lab only. It does not establish a useful destination, shellcode, or a reliable exploit for another build.

## Interpretation

- Keep the total crash region at 4,379 bytes while swapping the pattern for 4,368 `A`s, the `BBBB` EIP marker, and seven `C`s.
- Restart the local Crossfire service and replay the PoC; EIP=`0x42424242` confirms the marker reached the register.
- Preserve the register evidence, but do not claim a usable redirect or execution. Offset 4,368 and TCP/13327 belong only to this Crossfire build.

## Exam workflow

1. Start the isolated Crossfire lab under EDB and resume the process listening on loopback TCP/13327.
2. Run the fixed local PoC, which sends `setup sound ` + `A*4368 + B*4 + C*7` + the protocol terminator.
3. Inspect EIP at the crash. Confirm it is `0x42424242`; if not, verify the service was restarted and the same binary/input path is in use.
4. Record that the four-byte marker controls EIP in this run. Do not reuse the 4,368-byte offset; the following lesson inspects candidate registers/space.

## Commands
**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

Use these source-backed examples at the matching workflow stage. Replace lab-specific values with authorized inputs; check tool restrictions before exam use.

### Replay the measured Crossfire offset (loopback lab only)

```bash
python2 "/home/kali/Documents/Obsidian Vault/OSCP Notes/PEN-200/08 - Linux BO Example/65 - Controlling EIP/scripts/pwk-065-crossfire-eip-lab.py"
```

The clip assumes the offset is already measured; the command replays the `4368 A + 4 B + 7 C` marker test to `127.0.0.1:13327`. Run only with the isolated Crossfire lab service; the script intentionally triggers a crash.


## References

- [OffSec BOK](https://help.offsec.com/hc/en-us/articles/38543335188756-OSCP-Body-of-knowledge)
- [Current OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)

[← Linux Buffer Overflow](064%20-%20Linux%20Buffer%20Overflow%20%E2%80%94%20Crossfire%20Lab%20Setup.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Locating Space →](066%20-%20Locating%20Space%20%E2%80%94%20OSCP%20Study%20Summary.md)
