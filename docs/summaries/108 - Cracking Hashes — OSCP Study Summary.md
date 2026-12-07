---
title: "Cracking Hashes — OSCP Study Summary"
clip: pwk-108
tags:
  - oscp/pwk-video
  - oscp/cracking-hashes
---
# Cracking Hashes — OSCP Study Summary

[← Password Hashes](107%20-%20Password%20Hashes%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [LM and NTLM →](109%20-%20LM%20and%20NTLM%20%E2%80%94%20OSCP%20Study%20Summary.md)

**Search tags:** #oscp/clip/pwk-108 #oscp/bok/password-attacks #oscp/cracking-hashes

## Contents

- [Summary](#summary)
- [Interpretation](#interpretation)
- [Exam workflow](#exam-workflow)
- [Commands](#commands)
- [References](#references)

## Summary

- Offline cracking hashes candidate passwords locally and compares each result with a known hash; it does not send login requests to the target.
- Identify the algorithm from the hash’s source and file structure before selecting a format. Generic pattern guessers cannot reliably identify every application-specific format.
- Keep the original artifact and provenance. A format guess or John “loaded” message is not a password recovery.
- If a candidate is recovered, use `--show` to verify it; validate it against a service only if that separate test is authorized.

## Interpretation

- A hash-format tool offers candidates, not certainty; 32 hex characters may match several algorithms.
- Use source context and file layout to select the cracking format. If no hashes load, inspect parsing; if hashes load but no match, revisit candidates before changing the format.
- A recovered password is the result of a candidate match, while format detection and hash loading are only setup checks.

## Exam workflow

1. Confirm the hash artifact is authorized and preserve its original file/source.
2. Ask `hashid` for possible formats, then use source context to choose the correct one; do not rely on the guess alone.
3. Run an offline wordlist attempt with an explicit format and wordlist path.
4. Use `john --show` to distinguish a recovered candidate from a hash that merely parsed.
5. If unsuccessful, check format and input layout, then candidate-list relevance; avoid sending guesses to a live service unless separately authorized.

## Commands
**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

PWK 108 shows no command. These supplemental commands demonstrate the separate local workflow for a known authorized NTLM hash file:

```bash
hashid -m -j ntlm.hash
john --format=NT --wordlist=/usr/share/wordlists/rockyou.txt ntlm.hash
john --show --format=NT ntlm.hash
```

`hashid` suggestions are not proof; `--format=NT` is appropriate only when source context confirms NTLM. Check that the wordlist exists and is uncompressed/readable. A parsed hash is not a cracked password.


## References

- [Current OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)

[← Password Hashes](107%20-%20Password%20Hashes%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [LM and NTLM →](109%20-%20LM%20and%20NTLM%20%E2%80%94%20OSCP%20Study%20Summary.md)
