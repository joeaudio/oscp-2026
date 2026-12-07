---
title: "LM and NTLM — OSCP Study Summary"
clip: pwk-109
tags:
  - oscp/pwk-video
  - oscp/lm-and-ntlm
---
# LM and NTLM — OSCP Study Summary

[← Cracking Hashes](108%20-%20Cracking%20Hashes%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Port Redirection and Tunnelling: Map the Traffic Path →](110%20-%20Port%20Redirection%20and%20Tunnelling%20%E2%80%94%20Map%20the%20Traffic%20Path.md)

**Search tags:** #oscp/clip/pwk-109 #oscp/bok/password-attacks #oscp/lm-and-ntlm

## Contents

- [Summary](#summary)
- [Interpretation](#interpretation)
- [Exam workflow](#exam-workflow)
- [Commands](#commands)
- [References](#references)

## Summary

- LM is a weak legacy Windows password hash: it uppercases input, splits passwords into two seven-character blocks, and uses no salt, enabling efficient precomputation and reducing effective complexity.
- NTLM is case-sensitive and supports longer/Unicode passwords, but its stored hashes are also unsalted. Do not assume LM is present on a modern host; configuration and policy matter.
- The clip explains formats, not extraction. Preserve whether an artifact is raw NTLM or a username/LM/NT record before cracking.
- A parsed hash is not a recovered password; a candidate must actually match.

## Interpretation

- LM’s split/uppercase design makes it substantially weaker than NTLM; both formats’ lack of salt means identical passwords can produce identical stored values.
- The clip’s Vista-and-later default statement is historical guidance, not proof of a particular machine’s current configuration.
- Confirm artifact layout and source before choosing John’s `NT` format; a raw 32-hex string alone is not definitive.
- This lesson shows no SAM extraction command. Use only hash material obtained through an authorized path.

## Exam workflow

1. From an authorized artifact, determine whether the value is LM, NTLM, or a combined Windows account record.
2. Keep the source file and username fields intact; do not infer the format from length alone.
3. For confirmed NTLM, use the local offline workflow below; for LM, select the matching format and understand its legacy weakness.
4. Verify recovered candidates with the cracking tool’s display function. Do not claim recovery from a loaded hash or format guess.

## Commands
**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

No extraction command is shown. For an already authorized NTLM hash file, this supplemental offline example is:

```bash
john --format=NT --wordlist=/usr/share/wordlists/rockyou.txt ntlm.hash
john --show --format=NT ntlm.hash
```

Use `--format=NT` only when the artifact’s source/layout confirms NTLM. Check the wordlist path before running; cracking is a separate operation from collecting hashes.


## References

- [Current OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)

[← Cracking Hashes](108%20-%20Cracking%20Hashes%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Port Redirection and Tunnelling: Map the Traffic Path →](110%20-%20Port%20Redirection%20and%20Tunnelling%20%E2%80%94%20Map%20the%20Traffic%20Path.md)
