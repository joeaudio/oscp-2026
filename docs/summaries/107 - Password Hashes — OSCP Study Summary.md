---
title: "Password Hashes — OSCP Study Summary"
clip: pwk-107
tags:
  - oscp/pwk-video
  - oscp/password-hashes
---
# Password Hashes — OSCP Study Summary

[← Hydra](106%20-%20Hydra%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Cracking Hashes →](108%20-%20Cracking%20Hashes%20%E2%80%94%20OSCP%20Study%20Summary.md)

**Search tags:** #oscp/clip/pwk-107 #oscp/bok/password-attacks #oscp/password-hashes

## Contents

- [Summary](#summary)
- [Interpretation](#interpretation)
- [Exam workflow](#exam-workflow)
- [Commands](#commands)
- [References](#references)

## Summary

- A password verifier can store a digest instead of plaintext; on login, it hashes the supplied candidate and compares the result with the stored verifier.
- A hash is fixed-length for a specific algorithm, but digest lengths differ between algorithms. The hash alone does not reveal the original password.
- Keep the artifact’s source, account, and file format. A guessed algorithm or “hash loaded” message is not a recovered password.
- This clip is conceptual and shows no command or result; continue to PWK 108 for offline cracking workflow.

## Interpretation

- Hashing is one-way in intended use; cracking tries candidate plaintexts and compares their digests, rather than decrypting the hash.
- The same password can yield different stored values when a scheme uses unique salts; do not assume every system stores identical hashes for identical passwords.
- Preserve provenance and format. Never send real assessment hashes to public lookup services.
- A loaded hash confirms parsing only; a candidate is recovered only when a tested guess matches.

## Exam workflow

1. Identify where the hash came from and confirm the artifact is authorized to use.
2. Preserve the original value and surrounding file format/account fields; do not normalize or truncate it without evidence.
3. Determine the likely algorithm from source context and structure; string length alone is not enough.
4. If cracking is authorized, use a local format hint and a bounded offline workflow in [[pwk-108-summary|PWK 108]].
5. Record whether the hash merely parsed or whether a candidate actually matched.

## Commands
**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

This clip shows no executable command. For an authorized hash file, continue to the Password Attacks study sheet for a separately labeled `hashid`/John workflow; do not upload real hashes to public lookup sites.


## References

- [Current OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)

[← Hydra](106%20-%20Hydra%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Cracking Hashes →](108%20-%20Cracking%20Hashes%20%E2%80%94%20OSCP%20Study%20Summary.md)
