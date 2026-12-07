---
title: "Replacing Shellcode — OSCP Study Summary"
clip: pwk-087
tags:
  - oscp/pwk-video
  - oscp/replacing-shellcode
---
# Replacing Shellcode — OSCP Study Summary

[← Client-Side Attacks](086%20-%20Client-Side%20Attacks%20%E2%80%94%20Identify%20Vulnerable%20Client%20Software.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Java Applets →](088%20-%20Java%20Applets%20%E2%80%94%20OSCP%20Study%20Summary.md)

**Search tags:** #oscp/clip/pwk-087 #oscp/bok/client-side-attacks #oscp/replacing-shellcode

## Contents

- [Summary](#summary)
- [Interpretation](#interpretation)
- [Exam workflow](#exam-workflow)
- [Commands](#commands)
- [References](#references)

## Summary

- Preserve the exploit’s required representation as well as byte length; this Internet Explorer sample stores Unicode-formatted shellcode inside JavaScript.
- The original field expects 342 bytes and the replacement is 324 bytes, so the demonstrated padding difference is `342 − 324 = 18` bytes.
- Recalculate from the exact payload and target exploit each time. Eighteen bytes is specific to this old lab and does not transfer to another exploit.
- Correct length is only one compatibility condition; it does not prove the client is vulnerable or that execution will be reliable. Test only in the disposable course VM.

## Interpretation

- JavaScript string handling in the old exploit constrains the shellcode format; a raw byte payload cannot be substituted without preserving the expected encoding.
- Calculate the size difference from measured lengths (`342 - 324 = 18`) and add only the required padding for this sample.
- A successful-looking result in one old VM does not establish reliability on another OS, browser, or exploit version.
- The transferable exam skill is to preserve exploit assumptions and verify each edit. The legacy IE delivery path and reverse-shell payload are lab-only.

## Exam workflow

1. Confirm the exact client and exploit versions against the vendor advisory before modifying anything.
2. Record the original payload encoding and expected size from the exploit source.
3. Compare the replacement size with the required size; for this historical example, calculate `342 - 324` to obtain 18 bytes.
4. Preserve the expected format and pad only to the measured length. Recheck the final size before testing.
5. Treat this as a disposable lab exercise; matching length does not establish vulnerability or make the old client-side method exam-ready.

## Commands
**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

The source note omits the payload-generation command and bytes because this clip modifies a legacy browser exploit. The source-backed, safe check is the size calculation:

```bash
printf '%s\n' "$((342 - 324))"
```

Expected result: `18`. Recalculate with the actual required and generated lengths; do not reuse the lab’s 342/324 values for another exploit.


## References

- [“Modify and update memory corruption exploits”](https://help.offsec.com/hc/en-us/articles/38543335188756-OSCP-Body-of-knowledge)
- [OffSec OSCP+ Body of Knowledge](https://help.offsec.com/hc/en-us/articles/38543335188756-OSCP-Body-of-knowledge)
- [OSCP Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)
- [Current OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)

[← Client-Side Attacks](086%20-%20Client-Side%20Attacks%20%E2%80%94%20Identify%20Vulnerable%20Client%20Software.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Java Applets →](088%20-%20Java%20Applets%20%E2%80%94%20OSCP%20Study%20Summary.md)
