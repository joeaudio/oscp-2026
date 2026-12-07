---
title: "Authentication Bypass — OSCP Study Summary"
clip: pwk-092
tags:
  - oscp/pwk-video
  - oscp/authentication-bypass
---
# Authentication Bypass — OSCP Study Summary

[← SQL Injection](091%20-%20SQL%20Injection%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Error Based Enum →](093%20-%20Error%20Based%20Enum%20%E2%80%94%20OSCP%20Study%20Summary.md)

**Search tags:** #oscp/clip/pwk-092 #oscp/bok/sql-injection-attacks #oscp/authentication-bypass

## Contents

- [Summary](#summary)
- [Interpretation](#interpretation)
- [Exam workflow](#exam-workflow)
- [Commands](#commands)
- [References](#references)

## Summary

- The lab concatenates `user` and `pass` form values into a MySQL query; a crafted username changes the `WHERE` condition and comments out the password check.
- This app creates a session only when exactly one row is returned, so the lab string adds `LIMIT 1`; the same input may fail or authenticate differently in another query.
- Compare a known-wrong login with the one controlled test, then verify a protected page/session. A changed label or redirect alone is not proof of authentication.
- Parameterized queries keep login values as data instead of SQL syntax. Use manual tests only in authorized applications; `sqlmap` is prohibited by the current exam guide.

## Interpretation

- Query context and application logic control impact: the lab’s PHP handler requires exactly one returned row, which explains the `LIMIT 1` clause.
- MySQL `#` comments out the remaining query text in this same-line example; quoting and comment syntax vary by database and query construction.
- Successful bypass proves the lab accepted a crafted login condition. It does not prove access as a specific real user or reveal a password.
- Prevent the flaw with prepared/parameterized statements and a safe session decision based on the intended identity.

## Exam workflow

1. In an authorized lab, submit a known-wrong username/password and record the failed-login behavior.
2. Inspect the login query and session condition: this example requires exactly one database row.
3. Enter the lab username string below once, leaving the password as a dummy value; inspect the resulting page and session state.
4. If access is granted, verify a protected page and record the query logic that explains the result. Do not infer impersonation of a named account from the displayed username.
5. If it fails, compare field placement, quoting, comment syntax, database type, and row-count logic before changing anything. Use parameterized SQL as the remediation.

## Commands
**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

**Authorized training login only.** Enter this exact value in the username field after recording the baseline; use a dummy password:

```text
any' OR 1=1 LIMIT 1;#
```

`OR 1=1` makes the condition true, `LIMIT 1` matches the lesson app’s one-row session check, and `#` comments out the remaining MySQL query. This is specific to the vulnerable course query; do not try it against systems outside scope. See the linked manual SQLi sheet for troubleshooting.


## References

- [OffSec OSCP+ Body of Knowledge](https://help.offsec.com/hc/en-us/articles/38543335188756-OSCP-Body-of-knowledge)
- [Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)
- [Current OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)

[← SQL Injection](091%20-%20SQL%20Injection%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Error Based Enum →](093%20-%20Error%20Based%20Enum%20%E2%80%94%20OSCP%20Study%20Summary.md)
