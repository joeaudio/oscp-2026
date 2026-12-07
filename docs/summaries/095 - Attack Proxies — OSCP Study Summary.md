---
title: "Attack Proxies — OSCP Study Summary"
clip: pwk-095
tags:
  - oscp/pwk-video
  - oscp/attack-proxies
---
# Attack Proxies — OSCP Study Summary

[← Blind SQL Injection](094%20-%20Blind%20SQL%20Injection%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [SQLMap →](096%20-%20SQLMap%20%E2%80%94%20OSCP%20Study%20Summary.md)

**Search tags:** #oscp/clip/pwk-095 #oscp/bok/sql-injection-attacks #oscp/attack-proxies

## Contents

- [Summary](#summary)
- [Interpretation](#interpretation)
- [Exam workflow](#exam-workflow)
- [Commands](#commands)
- [References](#references)

## Summary

- Intercept one web request, change a client-controlled value, and compare the server response. This helps test whether validation exists only in the page or also on the server.
- If no request appears, confirm the browser is using Burp's proxy and the right target is in scope.
- If the request appears but `lang` is absent, inspect the full body and content type; the parameter may have a different name or encoding.
- If the page is unchanged, confirm the edited request was forwarded and compare the response in HTTP history.
- If the page returns an error, keep the original and changed requests. One error is a lead; repeat one controlled comparison before concluding.

## Interpretation

- If no request appears, confirm the browser is using Burp's proxy and the right target is in scope.
- If the request appears but `lang` is absent, inspect the full body and content type; the parameter may have a different name or encoding.
- If the page is unchanged, confirm the edited request was forwarded and compare the response in HTTP history.
- If the page returns an error, keep the original and changed requests. One error is a lead; repeat one controlled comparison before concluding.

## Exam workflow

1. In an authorized lab, record the normal guestbook search using Language `EN` and query `secure`.
2. In Burp Community, turn on **Proxy → Intercept**, submit the same POST form, and inspect the request body.
3. Change only `lang=en` to `lang='` (form-encoded as `lang=%27`) and forward the request once.
4. Compare the response with the baseline. A SQL syntax error suggests the value reached a query; it does not prove data access or authentication bypass.
5. Save both requests and use one controlled manual SQLi check if a next step is justified. Burp Community is permitted by the current exam guide; the historical Tamper Data add-on is unnecessary.

## Commands
**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

This is a browser/proxy workflow, not a shell-command lesson. In Burp Community use **Proxy → Intercept → Intercept on**, submit the form, edit only the POST body field `lang=en` to `lang=%27`, then **Forward**. Compare the returned response with the saved baseline; do not treat one error as proof beyond the input affecting the query.


## References

- [OSCP+ Body of Knowledge](https://help.offsec.com/hc/en-us/articles/38543335188756-OSCP-Body-of-knowledge)
- [OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)
- [Current OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)

[← Blind SQL Injection](094%20-%20Blind%20SQL%20Injection%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [SQLMap →](096%20-%20SQLMap%20%E2%80%94%20OSCP%20Study%20Summary.md)
