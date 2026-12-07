---
title: "Medusa — OSCP Study Summary"
clip: pwk-104
tags:
  - oscp/pwk-video
  - oscp/medusa
---
# Medusa — OSCP Study Summary

[← Online Attacks](103%20-%20Online%20Attacks%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Ncrack →](105%20-%20Ncrack%20%E2%80%94%20OSCP%20Study%20Summary.md)

**Search tags:** #oscp/clip/pwk-104 #oscp/bok/password-attacks #oscp/medusa

## Contents

- [Summary](#summary)
- [Interpretation](#interpretation)
- [Exam workflow](#exam-workflow)
- [Commands](#commands)
- [References](#references)

## Summary

- Medusa’s HTTP module can test a password file against a protected directory, but this is HTTP directory authentication, not the HTTP POST login form named in the BOK.
- Confirm the endpoint type, user, path, list, authorization, and lockout/rate limits before any online attempt.
- The clip shows one `ACCOUNT CHECK` progress line from a 49,305-entry list; it does not show a valid credential.
- Historical Medusa 2.0 treats `-T` differently from current Medusa 2.3 documentation (`-T` hosts, `-t` login tests). Check installed help; do not copy the video’s thread interpretation blindly. Tool permission is not established by the course clip.

## Interpretation

- `-M http -m DIR:/admin` targets protected-directory authentication; it does not describe a POST form’s field names/body.
- Current Medusa uses case-sensitive option meanings: `-t` is concurrent login attempts, while `-T` is concurrent hosts. The 2013 course image is an older version.
- Progress output means attempts started. This clip records no success; do not claim that a password was found.
- Repeated online attempts can create lockouts/logs. Keep scope and the service’s allowed rate in view.

## Exam workflow

1. Confirm the endpoint is in scope and uses HTTP directory authentication; this module does not test a custom form.
2. Validate the single username, protected path, and small authorized candidate file. Check lockout/rate limits and the current Exam Guide before use.
3. Check installed Medusa help for the version’s `-t`/`-T` meanings.
4. If explicitly permitted, run one bounded lab attempt and inspect for an actual account result; progress output is not a match.
5. Stop on rate limiting, lockout warnings, or scope uncertainty. Record the endpoint and observed result.

## Commands
**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

**Historical course-lab command, not confirmed exam-permitted.** Current installations use `-t` for concurrent logins; verify `medusa -h`/module help and use only with explicit authorization and known attempt limits.

```bash
medusa -h 192.0.2.10 -u admin -P /tmp/candidates.txt -M http -m DIR:/admin -t 1
medusa -M http -q
```

`192.0.2.10`, `admin`, and `/tmp/candidates.txt` are example values to replace in an authorized lab. `-t 1` keeps concurrent logins low; it does not prevent lockouts or make the command exam-approved. The lesson’s source form uses `-T 20`, whose current meaning differs.


## References

- [OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)
- [OSCP+ Body of Knowledge](https://help.offsec.com/hc/en-us/articles/38543335188756-OSCP-Body-of-knowledge)
- [Current OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)

[← Online Attacks](103%20-%20Online%20Attacks%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Ncrack →](105%20-%20Ncrack%20%E2%80%94%20OSCP%20Study%20Summary.md)
