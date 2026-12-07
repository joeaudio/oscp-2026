---
title: "WCE — OSCP Study Summary"
clip: pwk-100
tags:
  - oscp/pwk-video
  - oscp/wce
---
# WCE — OSCP Study Summary

[← PWdump and FGdump](099%20-%20PWdump%20and%20FGdump%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Passing the Hash →](101%20-%20Passing%20the%20Hash%20%E2%80%94%20OSCP%20Study%20Summary.md)

**Search tags:** #oscp/clip/pwk-100 #oscp/bok/password-attacks #oscp/wce

## Contents

- [Summary](#summary)
- [Interpretation](#interpretation)
- [Exam workflow](#exam-workflow)
- [Commands](#commands)
- [References](#references)

## Summary

- Treat Windows memory credential extraction and offline cracking as separate operations. WCE is a legacy lab tool; the exam-relevant study step here is cracking an authorized NTLM hash file.
- John loads the lesson’s pwdump file as NTLM but reports ambiguous format names; specify `--format=NT` when the source context confirms it.
- A default John run can spend time without finding a candidate. Pass the intended wordlist explicitly, then use `--show` to verify any match.
- A cracked hash yields a candidate password only; it does not prove reuse on another service. Validate credentials only within scope and at the allowed rate.
- WCE reads credentials from memory and is not named by the current exam guide; do not treat it as an exam command.

## Interpretation

- No hashes loaded: verify pwdump line structure and that the hash field is complete.
- Ambiguous format: choose `--format=NT` only when source/file context confirms NTLM; hex length alone is insufficient.
- Zero candidates: confirm the wordlist path and attack mode before broadening the search.
- Candidate found: use `--show`, then separately validate only against an authorized service; do not assume password reuse.

## Exam workflow

1. Use only an authorized supplied/recovered hash file; do not collect credentials from a host unless that access is explicitly in scope.
2. Confirm the file format and hash type from its source context; use an explicit John format when needed.
3. Run a bounded offline dictionary attempt with the intended wordlist and monitor progress.
4. Run `john --show` to verify any candidate. The video itself found no password during its default run.
5. Validate a candidate against a service only when credential testing is authorized; a local crack does not establish reuse.

## Commands
**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

```bash
# Offline authorized NTLM hash file; confirm the file and wordlist paths first.
john --format=NT --wordlist=/usr/share/wordlists/rockyou.txt hashes.txt
john --show --format=NT hashes.txt
```

John's unqualified `john hashes.txt` is the course’s exploratory run, but it can choose an unintended/default attack. Prefer the explicit wordlist command above. WCE’s memory credential extraction command is omitted from the exam workflow; it is historical lab-only content.


## References

- [OSCP+ Body of Knowledge](https://help.offsec.com/hc/en-us/articles/38543335188756-OSCP-Body-of-knowledge)
- [OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)
- [Current OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)

[← PWdump and FGdump](099%20-%20PWdump%20and%20FGdump%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Passing the Hash →](101%20-%20Passing%20the%20Hash%20%E2%80%94%20OSCP%20Study%20Summary.md)
