---
title: "Hydra — OSCP Study Summary"
clip: pwk-106
tags:
  - oscp/pwk-video
  - oscp/hydra
---
# Hydra — OSCP Study Summary

[← Ncrack](105%20-%20Ncrack%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Password Hashes →](107%20-%20Password%20Hashes%20%E2%80%94%20OSCP%20Study%20Summary.md)

**Search tags:** #oscp/clip/pwk-106 #oscp/bok/password-attacks #oscp/hydra

## Contents

- [Summary](#summary)
- [Interpretation](#interpretation)
- [Exam workflow](#exam-workflow)
- [Commands](#commands)
- [References](#references)

## Summary

- Hydra submits candidate passwords to a live FTP service; unlike offline cracking, each attempt is visible to the target and may be logged or trigger account lockout.
- Choose the host/account from authorized evidence, use a small justified list, and check lockout/rate limits before testing.
- A reported credential applies only to that FTP host/account at that time; it does not prove reuse on another service.
- Hydra is not named in the current Exam Guide; this lesson does not establish exam permission. Verify official rules before considering any automated login test.

## Interpretation

- Failed login attempts create target-side evidence and may lock valid users; do not launch a large list blindly.
- FTP syntax must match the service; a generic `ftp` module is not interchangeable with HTTP, SSH, or RDP.
- A positive result proves one credential worked on one tested endpoint; a negative run proves only that the supplied candidates were not confirmed.
- The course’s 16-task setting is historical and not a safe default. Rate and tool permission must follow the assessment rules.

## Exam workflow

1. Confirm FTP and the target are in scope; identify the account from authorized evidence and check lockout policy.
2. Verify a small candidate file and current exam/tool rules before sending any attempts.
3. If permitted, use the source-shaped Hydra FTP command below with a bounded rate; monitor for lockout or throttling and stop immediately if triggered.
4. Treat a reported match as valid only for the tested service/account. Verify in the same authorized scope; do not assume credential reuse.
5. Record attempt limits and results without exposing recovered passwords unnecessarily.

## Commands
**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

**Authorized lab only; Hydra permission is not established by the course.** Use a small approved list and one task to reduce load; check service lockout policy first.

```bash
hydra -l 'admin' -P '/tmp/candidates.txt' -t 1 -v 192.0.2.10 ftp
```

The reserved IP, username, and file are examples to replace in an authorized lab. The course demo uses 16 parallel tasks; this note uses one task as a safer bounded example, not as a claim about the exact screenshot command. A match applies only to this FTP service/account.


## References

- [OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)
- [OSCP+ Body of Knowledge](https://help.offsec.com/hc/en-us/articles/38543335188756-OSCP-Body-of-knowledge)
- [Current OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)

[← Ncrack](105%20-%20Ncrack%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Password Hashes →](107%20-%20Password%20Hashes%20%E2%80%94%20OSCP%20Study%20Summary.md)
