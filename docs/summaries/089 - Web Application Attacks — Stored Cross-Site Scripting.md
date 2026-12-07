---
title: "Web Application Attacks — Stored Cross-Site Scripting"
clip: pwk-089
tags:
  - oscp/pwk-video
  - oscp/web-application-attacks
---
# Web Application Attacks — Stored Cross-Site Scripting

[← Java Applets](088%20-%20Java%20Applets%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Local File Inclusion →](090%20-%20Local%20File%20Inclusion%20%E2%80%94%20OSCP%20Study%20Summary.md)

**Search tags:** #oscp/clip/pwk-089 #oscp/bok/introduction-to-web-applications/xss #oscp/web-application-attacks

## Contents

- [Summary](#summary)
- [Interpretation](#interpretation)
- [Exam workflow](#exam-workflow)
- [Commands](#commands)
- [References](#references)

## Summary

- Identify stored XSS when an application saves attacker-controlled content and later returns it to another browser without context-appropriate output encoding.
- In an authorized test, submit a harmless marker and revisit the page; a JavaScript alert confirms browser-side script execution in that page context.
- An alert proves XSS, not server compromise or account access. Do not collect session cookies; document the affected field/page and likely user context.
- Fix by encoding output for its HTML/attribute/JavaScript context. Input filtering alone is not a reliable defense.

## Interpretation

- The stored value is the source; the browser’s HTML/JavaScript parser is the execution sink when the response is rendered unsafely.
- Revisit the affected page after submitting the marker: persistence distinguishes stored XSS from a one-request reflected result.
- A harmless alert confirms code execution only in the browser’s site context. Cookie theft or actions against other users are not needed to prove the flaw.
- Apply output encoding at the point data enters the response, using the right encoding for that context; use a fixed safe design for rich HTML.

## Exam workflow

1. In an authorized test application, identify a field whose value is saved and later displayed to visitors; record a normal baseline.
2. Submit the harmless alert marker below as the field value, then reload the affected page in the test browser.
3. If the alert runs, record the exact field, page, and persistence behavior. Do not read or exfiltrate cookies or test against real users.
4. Inspect the returned HTML to identify the output context and report the missing context-aware encoding; distinguish the finding from server-side code execution.

## Commands
**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

The clip uses a browser form, not a terminal command. In an authorized local lab, the harmless proof string is:

```html
<script>alert("XSS")</script>
```

Enter it only into the lab’s stored-comment field, revisit the page, and confirm the alert. It does not collect data or prove account takeover. Follow the linked lesson for output-encoding references.


## References

- [“Understand Cross-Site Scripting vulnerability types” and “Exploit basic Cross-Site Scripting”](https://help.offsec.com/hc/en-us/articles/38543335188756-OSCP-Body-of-knowledge)
- [OWASP XSS Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html)
- [OffSec OSCP+ Body of Knowledge](https://help.offsec.com/hc/en-us/articles/38543335188756-OSCP-Body-of-knowledge)
- [Current OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)

[← Java Applets](088%20-%20Java%20Applets%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Local File Inclusion →](090%20-%20Local%20File%20Inclusion%20%E2%80%94%20OSCP%20Study%20Summary.md)
