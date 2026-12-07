---
title: "Crunch — OSCP Study Summary"
clip: pwk-098
tags:
  - oscp/pwk-video
  - oscp/crunch
---
# Crunch — OSCP Study Summary

[← Password Attacks](097%20-%20Password%20Attacks%20%E2%80%94%20Wordlist%20Selection.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [PWdump and FGdump →](099%20-%20PWdump%20and%20FGdump%20%E2%80%94%20OSCP%20Study%20Summary.md)

**Search tags:** #oscp/clip/pwk-098 #oscp/bok/password-attacks #oscp/crunch

## Contents

- [Summary](#summary)
- [Interpretation](#interpretation)
- [Exam workflow](#exam-workflow)
- [Commands](#commands)
- [References](#references)

## Summary

- Use Crunch when evidence supports a narrow password pattern; estimate the keyspace before generating or saving candidates.
- The lesson’s 16-character/six-position list has 16,777,216 entries (~112 MB); its patterned eight-character example estimates ~19.1 billion entries (~160 GB). Do not generate either blindly on a time- or disk-limited exam VM.
- A safer practice example is a four-digit PIN list: 10,000 candidates. Count the output, then use it only against an authorized offline hash or explicitly permitted login test.
- If John loads no hashes, check format/input. If it loads but finds none, revisit the assumed pattern before increasing list size.

## Interpretation

- Candidate count grows multiplicatively across positions; estimate before writing to disk. The course’s custom pattern would produce about 160 GB.
- `-o` names an output file, so choose a writable location with enough space and verify the line count.
- Offline hash cracking and online login guessing are different; online tests need scope and attempt limits.
- John’s “no hashes loaded” indicates an input/format problem; a valid load with zero matches may indicate a wrong pattern or unsuitable list.

## Exam workflow

1. Identify whether you have an authorized offline hash or an online service, and record the evidence supporting a password pattern.
2. Calculate the candidate count before generating; reduce length/charset/pattern if the output is too large.
3. Generate a bounded list in a writable location and verify its line count.
4. For an authorized offline NTLM file, pass the list explicitly to John and inspect `--show` for a recovered match.
5. For online guessing, follow only the engagement’s attempt limits; do not send generated lists to a service without explicit authorization.

## Commands
**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

```bash
# Bounded example: generate all four-digit PIN candidates (10,000 lines).
crunch 4 4 0123456789 -o /tmp/pin4.txt
wc -l /tmp/pin4.txt

# Offline authorized NTLM practice; hashes.txt must contain a valid NTLM hash file.
john --format=NT --wordlist=/tmp/pin4.txt hashes.txt
john --show --format=NT hashes.txt
```

Do not run the lesson’s 8-character pattern command as written: its estimated 160 GB output can fill the disk. Generate candidates only from a narrow, evidence-based pattern. Online attempts require separate authorization and rate limits.


## References

- [OSCP+ Body of Knowledge](https://help.offsec.com/hc/en-us/articles/38543335188756-OSCP-Body-of-knowledge)
- [Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)
- [Current OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)

[← Password Attacks](097%20-%20Password%20Attacks%20%E2%80%94%20Wordlist%20Selection.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [PWdump and FGdump →](099%20-%20PWdump%20and%20FGdump%20%E2%80%94%20OSCP%20Study%20Summary.md)
