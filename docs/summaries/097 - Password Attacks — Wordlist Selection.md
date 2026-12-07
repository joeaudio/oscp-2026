---
title: "Password Attacks — Wordlist Selection"
clip: pwk-097
tags:
  - oscp/pwk-video
  - oscp/password-attacks
---
# Password Attacks — Wordlist Selection

[← SQLMap](096%20-%20SQLMap%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Crunch →](098%20-%20Crunch%20%E2%80%94%20OSCP%20Study%20Summary.md)

**Search tags:** #oscp/clip/pwk-097 #oscp/bok/password-attacks #oscp/password-attacks

## Contents

- [Summary](#summary)
- [Interpretation](#interpretation)
- [Exam workflow](#exam-workflow)
- [Commands](#commands)
- [References](#references)

## Summary

- First determine whether the evidence is an offline password hash or an in-scope online login; the methods and risks differ.
- Inventory `/usr/share/wordlists/` and check the exact candidate path. PWK 97 shows `rockyou.txt.gz`, a compressed list that may need extraction before a later tool can consume it.
- Select a list based on the target/service and evidence; a larger list does not fix a wrong hash format or login method.
- Online guessing can trigger lockouts/alerts and requires explicit authorization and attempt limits. This clip only inventories lists; it does not perform either kind of attack.

## Interpretation

- `ls -l /usr/share/wordlists/` shows installed names, sizes, and permissions; the lesson’s Kali image contains `rockyou.txt.gz`.
- A `.gz` suffix means compressed data; first check the later tool’s input requirements and available disk space before extracting.
- Offline cracking works from a captured hash; online guessing sends authentication attempts to a service. Do not confuse their authorization and operational impact.
- If a later attempt fails, validate the hash type or service request before changing wordlists.

## Exam workflow

1. Identify what you have: a password hash to crack offline, or an authorized service login to test online.
2. List Kali’s installed wordlists and confirm the chosen file exists and is readable.
3. Check whether the file is compressed; extract it only if the next authorized tool requires plain text and disk space is sufficient.
4. Choose the later cracking/guessing workflow based on hash type or service evidence. For online testing, confirm account scope and attempt limits first.

## Commands
**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

PWK 97 shows this exact inventory command; it inspects available files and does not start password guessing:

```bash
ls -l /usr/share/wordlists/
file /usr/share/wordlists/rockyou.txt.gz
```

The second line is a supplemental check of the lesson’s compressed example. Installed lists vary; do not assume `rockyou.txt.gz` exists on every Kali image.


## References

- [OSCP+ Body of Knowledge](https://help.offsec.com/hc/en-us/articles/38543335188756-OSCP-Body-of-knowledge)
- [OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)
- [Current OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)

[← SQLMap](096%20-%20SQLMap%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Crunch →](098%20-%20Crunch%20%E2%80%94%20OSCP%20Study%20Summary.md)
