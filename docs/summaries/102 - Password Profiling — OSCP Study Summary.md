---
title: "Password Profiling — OSCP Study Summary"
clip: pwk-102
tags:
  - oscp/pwk-video
  - oscp/password-profiling
---
# Password Profiling — OSCP Study Summary

[← Passing the Hash](101%20-%20Passing%20the%20Hash%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Online Attacks →](103%20-%20Online%20Attacks%20%E2%80%94%20OSCP%20Study%20Summary.md)

**Search tags:** #oscp/clip/pwk-102 #oscp/bok/password-attacks #oscp/password-profiling

## Contents

- [Summary](#summary)
- [Interpretation](#interpretation)
- [Exam workflow](#exam-workflow)
- [Commands](#commands)
- [References](#references)

## Summary

- Profile only from information gathered within scope: the lesson’s fictional `megacorp1.com` product term `nanobots` becomes a seed, not an assumed password.
- CeWL extracts candidate words; John’s configured rule appends two digits, producing `nanobots93` in the course output. Finding a string in the generated list does not prove it is a valid credential.
- Keep the mutation narrow and count output before any later test. The lesson’s ~49,303 candidates reflect its exact seeds and John rule configuration.
- Use the list against an authorized offline hash or a specifically permitted, rate-limited login test; do not test credentials against unrelated systems.

## Interpretation

- CeWL output depends on site content and crawl settings; the fictional product term is not target evidence outside the example.
- John’s rule configuration determines the mutation. A seed plus two decimal digits can generate a bounded suffix pattern, but enabling broad default rules may create many more candidates.
- `--stdout` generates candidates without testing them; `grep -x` confirms an exact complete-line match, not a successful login.
- Count candidates and stop if the mutation expands too far; validate credentials only in a separate authorized step.

## Exam workflow

1. Confirm the website is in scope and collect a small seed list from relevant public words.
2. Inspect the seed list and confirm a known, evidence-based term appears.
3. Add the source rule `$[0-9]$[0-9]` under John’s wordlist rule section; do not overwrite the system configuration.
4. Generate candidates to a file with `--stdout`, count them, and search for the expected mutation.
5. Treat list membership only as candidate generation. Any password test is a separate action requiring authorization and attempt limits.

## Commands
**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

```bash
# Documentation address; replace with an authorized website.
cewl http://192.0.2.10/ -m 6 -w candidate-seeds.txt
grep -x 'nanobots' candidate-seeds.txt
```

Before generation, add the lesson’s narrow rule under the existing `[List.Rules:Wordlist]` section in John’s configuration:

```text
$[0-9]$[0-9]
```

Then generate and inspect candidates:

```bash
# Applies configured wordlist rules and writes candidates without testing hashes.
john --wordlist=candidate-seeds.txt --rules --stdout > candidates.txt
wc -l candidates.txt
grep -x 'nanobots93' candidates.txt
```

The site and terms above are fictional examples. John’s output depends on the configured rule set; verify the two-digit rule before generation and keep the resulting list bounded. A matching line is not a recovered password.


## References

- [OSCP+ Body of Knowledge](https://help.offsec.com/hc/en-us/articles/38543335188756-OSCP-Body-of-knowledge)
- [Current OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)

[← Passing the Hash](101%20-%20Passing%20the%20Hash%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Online Attacks →](103%20-%20Online%20Attacks%20%E2%80%94%20OSCP%20Study%20Summary.md)
