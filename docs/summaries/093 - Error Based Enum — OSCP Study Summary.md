---
title: "Error Based Enum — OSCP Study Summary"
clip: pwk-093
tags:
  - oscp/pwk-video
  - oscp/error-based-enum
---
# Error Based Enum — OSCP Study Summary

[← Authentication Bypass](092%20-%20Authentication%20Bypass%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Blind SQL Injection →](094%20-%20Blind%20SQL%20Injection%20%E2%80%94%20OSCP%20Study%20Summary.md)

**Search tags:** #oscp/clip/pwk-093 #oscp/bok/sql-injection-attacks #oscp/error-based-enum

## Contents

- [Summary](#summary)
- [Interpretation](#interpretation)
- [Exam workflow](#exam-workflow)
- [Commands](#commands)
- [References](#references)

## Summary

- First establish a baseline, then increase `ORDER BY` positions until the first invalid column. In this query, 1–6 work and 7 errors, so the result has six columns.
- Match a `UNION SELECT` to the original six-column shape; use harmless markers to find which result position the page renders. This lab displays column 5.
- Only after the position is known, ask a narrow question such as database version or current DB user. Do not dump user data unless explicitly authorized.
- If errors are suppressed, use the controlled Boolean/timing comparison in [[pwk-094-summary|PWK 94]]; inconsistent output calls for a baseline/parameter check, not more rapid requests.

## Interpretation

- The first invalid `ORDER BY` position establishes a column-count boundary for that query; it does not describe every page or endpoint.
- A `UNION` must return the same number of expressions as the original `SELECT`, with compatible types; only some columns may be rendered in the response.
- Visible version/user output proves the selected query value reached the page. It does not prove arbitrary table access or permission to extract credentials.
- Keep requests manual and one at a time. If errors are hidden, follow the blind test in PWK 94 rather than guessing with automated SQLi tools.

## Exam workflow

1. In an authorized lab, record the normal response and test one quote to determine whether an error is exposed.
2. Increase the `ORDER BY` index one at a time; stop at the first invalid value. The lesson’s six-column query fails at 7.
3. Submit a six-expression `UNION ALL SELECT` with distinct harmless markers; identify which position appears in the page (column 5 in this lab).
4. Use the visible position for a bounded check such as `@@version` or `user()`, then stop when the question is answered.
5. If the result differs from the lab, re-check the endpoint/query shape and data types; do not assume six columns or visible column 5 elsewhere.

## Commands
**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

**MySQL lab inputs only.** Enter these in the vulnerable `id` parameter shown in the course lab. They demonstrate column discovery, visible-position discovery, and a narrow version check; use only if authorized.

```text
738 ORDER BY 6
738 ORDER BY 7
738 UNION ALL SELECT 1,2,3,4,5,6
738 UNION ALL SELECT 1,2,3,4,@@version,6
```

Expected in this specific lab: `ORDER BY 6` succeeds, `ORDER BY 7` reports an invalid column, and the page renders the fifth `UNION` value. If the endpoint/query differs, these values do not apply. For schema or data enumeration, use the shared study sheet and minimum necessary evidence; do not dump credentials by default.


## References

- [OffSec OSCP+ Body of Knowledge](https://help.offsec.com/hc/en-us/articles/38543335188756-OSCP-Body-of-knowledge)
- [Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)
- [OWASP SQL Injection Testing Guide](https://wstg.owasp.org/stable/4-Web_Application_Security_Testing/07-Input_Validation_Testing/05-Testing_for_SQL_Injection/)
- [Current OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)

[← Authentication Bypass](092%20-%20Authentication%20Bypass%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Blind SQL Injection →](094%20-%20Blind%20SQL%20Injection%20%E2%80%94%20OSCP%20Study%20Summary.md)
