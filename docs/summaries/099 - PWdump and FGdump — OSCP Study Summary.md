---
title: "PWdump and FGdump — OSCP Study Summary"
clip: pwk-099
tags:
  - oscp/pwk-video
  - oscp/pwdump-and-fgdump
---
# PWdump and FGdump — OSCP Study Summary

[← Crunch](098%20-%20Crunch%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [WCE →](100%20-%20WCE%20%E2%80%94%20OSCP%20Study%20Summary.md)

**Search tags:** #oscp/clip/pwk-099 #oscp/bok/password-attacks #oscp/pwdump-and-fgdump

## Contents

- [Summary](#summary)
- [Interpretation](#interpretation)
- [Exam workflow](#exam-workflow)
- [Commands](#commands)
- [References](#references)

## Summary

- FGdump reads protected Windows credential data and requires administrative access in the lesson’s Windows Server 2008 lab; it is a legacy collection method, not a current-target recipe.
- A successful dump creates hash material, not recovered plaintext. In the example, LM fields are blank while NTLM fields remain present; interpret each field separately.
- Keep collection and cracking separate. Use only authorized provided/recovered hash material; do not attempt to bypass access controls to obtain it.
- FGdump’s DLL-based memory access is historical lab content and is not named by the current exam guide. The clip does not establish compatibility with modern Windows.

## Interpretation

- The demonstrated collection step requires an Administrator context; without it, stop rather than attempting to elevate through an unapproved method.
- If FGdump fails, the tool/OS bitness or protected-process access may be incompatible; the clip tests only its historical Server 2008 lab.
- Blank LM fields do not mean NTLM is absent. Preserve the pwdump layout and identify the NTLM field before offline cracking.
- A valid dump is not a cracked password and does not prove that the same credentials work on another host.

## Exam workflow

1. Confirm the Windows host and credential artifact are in scope; run `whoami` to establish the current account.
2. In the source lab only, proceed with the historical utility only if already authorized administrative access exists.
3. Inspect the resulting pwdump-format file and identify NTLM separately from blank LM fields.
4. Use the authorized hash file for offline cracking in PWK 100; do not treat collection success as password recovery.
5. Do not transfer the old FGdump method to a current Windows target without confirming compatibility and exam rules.

## Commands
**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

`whoami` is the clip’s access-context check. FGdump itself is retained only as a historical Windows Server 2008 lab invocation; it reads protected credential data and is not an exam recommendation.

```bash
whoami
```

**Isolated historical lab only, with authorized Administrator access:**

```cmd
fgdump.exe
```

Inspect the output file and treat the hashes as sensitive. Do not run the tool against exam targets or systems outside the explicit lab scope.


## References

- [OSCP+ Body of Knowledge](https://help.offsec.com/hc/en-us/articles/38543335188756-OSCP-Body-of-knowledge)
- [OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)
- [Current OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)

[← Crunch](098%20-%20Crunch%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [WCE →](100%20-%20WCE%20%E2%80%94%20OSCP%20Study%20Summary.md)
