---
title: "SQLMap — OSCP Study Summary"
clip: pwk-096
tags:
  - oscp/pwk-video
  - oscp/sqlmap
---
# SQLMap — OSCP Study Summary

[← Attack Proxies](095%20-%20Attack%20Proxies%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Password Attacks →](097%20-%20Password%20Attacks%20%E2%80%94%20Wordlist%20Selection.md)

**Search tags:** #oscp/clip/pwk-096 #oscp/bok/sql-injection-attacks #oscp/sqlmap

## Contents

- [Summary](#summary)
- [Interpretation](#interpretation)
- [Exam workflow](#exam-workflow)
- [Commands](#commands)
- [References](#references)

## Summary

- Recognize what automated SQL injection tooling can do, then choose the permitted manual method during the OSCP exam.
- Automation can crawl, test, extract, and attempt operating-system access; those are distinct levels of impact.
- ☠️ The exam guide overrides a course demonstration: SQLmap is prohibited during the OSCP exam.
- Manual tests from the shared sheet are the permitted study path for this objective.

## Interpretation

- Automation can crawl, test, extract, and attempt operating-system access; those are distinct levels of impact.
- ☠️ The exam guide overrides a course demonstration: SQLmap is prohibited during the OSCP exam.
- Manual tests from the shared sheet are the permitted study path for this objective.

## Exam workflow

1. Recognize the course demo’s stages: automated crawl/test, database dump, then attempted OS command access; each step increases impact.
2. Do not run SQLmap against an OSCP exam target: the current exam guide prohibits SQLmap and equivalent automatic SQLi exploitation tools.
3. Use the manual request workflow instead: baseline, one parameter change, compare error/Boolean/UNION behavior, and record the minimum evidence.
4. Keep the historical command below only to understand what the lesson did; do not copy it into an exam runbook. See [[OSCP Notes/PEN-200/15 - Web Application Attacks/01 - Cheat Sheets#SQL injection manual workflow and strings|manual SQLi workflow]].

## Commands
**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

Historical lesson command for recognition only. SQLmap is prohibited in the OSCP exam; do not execute this command against exam targets:

### Historical SQLmap command — prohibited in the exam

```bash
sqlmap -u 'http://192.0.2.18/comment.php?id=738' --dbms=mysql --dump --threads=5
```


## References

- [OSCP+ Body of Knowledge](https://help.offsec.com/hc/en-us/articles/38543335188756-OSCP-Body-of-knowledge)
- [OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)
- [Current OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)

[← Attack Proxies](095%20-%20Attack%20Proxies%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Password Attacks →](097%20-%20Password%20Attacks%20%E2%80%94%20Wordlist%20Selection.md)
