---
title: "SQL Injection — OSCP Study Summary"
clip: pwk-091
tags:
  - oscp/pwk-video
  - oscp/sql-injection
---
# SQL Injection — OSCP Study Summary

[← Local File Inclusion](090%20-%20Local%20File%20Inclusion%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Authentication Bypass →](092%20-%20Authentication%20Bypass%20%E2%80%94%20OSCP%20Study%20Summary.md)

**Search tags:** #oscp/clip/pwk-091 #oscp/bok/sql-injection-attacks #oscp/sql-injection

## Contents

- [Summary](#summary)
- [Interpretation](#interpretation)
- [Exam workflow](#exam-workflow)
- [Commands](#commands)
- [References](#references)

## Summary

- SQL injection occurs when an application combines untrusted input with SQL syntax so the database interprets part of the input as instructions rather than data.
- Impact depends on the query, database privileges, and application behavior; possible read/write impact must be demonstrated, not assumed from an input field.
- Establish the normal response and identify the database/application before selecting a test; syntax and error behavior differ across systems.
- Prevent injection with parameterized queries that keep SQL structure separate from user values. This introductory clip shows no test payload or command.

## Interpretation

- The vulnerable boundary is where the application builds a query from user-controlled text; the database then parses that text as SQL.
- A changed/error response is a lead, not proof. Compare controlled inputs against a baseline and confirm the result manually.
- Parameterized queries separate values from query structure; escaping or filtering alone is not a reliable substitute.
- The course introduces PHP/MySQL, but other database engines need different syntax. Use the linked manual workflow sheet for exam-ready tests.

## Exam workflow

1. Select an in-scope form field or request parameter and record the ordinary response for a known value.
2. Identify the application/database where evidence allows; choose one low-impact manual test matching that stack.
3. Change one input at a time and compare response, error, or timing with the baseline. Confirm any signal with a second controlled check.
4. Report only what the evidence shows; do not infer data access or write capability from a generic error.
5. Use the linked [[OSCP Notes/PEN-200/15 - Web Application Attacks/01 - Cheat Sheets#SQL injection manual workflow and strings|manual SQL injection workflow]] for concrete tests; `sqlmap` is prohibited by the current exam guide.

## Commands
**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

PWK 91 introduces the concept but shows no request, payload, or command. Use the linked manual SQL injection study sheet after identifying the authorized endpoint and parameter. Do not use `sqlmap`; the current OffSec Exam Guide prohibits it.


## References

- [“Manually identify SQL injection vulnerabilities”](https://help.offsec.com/hc/en-us/articles/38543335188756-OSCP-Body-of-knowledge)
- [OWASP SQL Injection Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html)
- [OffSec OSCP+ Body of Knowledge](https://help.offsec.com/hc/en-us/articles/38543335188756-OSCP-Body-of-knowledge)
- [OWASP Web Security Testing Guide — SQL Injection](https://wstg.owasp.org/stable/4-Web_Application_Security_Testing/07-Input_Validation_Testing/05-Testing_for_SQL_Injection/)
- [Current OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)

[← Local File Inclusion](090%20-%20Local%20File%20Inclusion%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Authentication Bypass →](092%20-%20Authentication%20Bypass%20%E2%80%94%20OSCP%20Study%20Summary.md)
