---
title: "Local File Inclusion — OSCP Study Summary"
clip: pwk-090
tags:
  - oscp/pwk-video
  - oscp/local-file-inclusion
---
# Local File Inclusion — OSCP Study Summary

[← Web Application Attacks](089%20-%20Web%20Application%20Attacks%20%E2%80%94%20Stored%20Cross-Site%20Scripting.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [SQL Injection →](091%20-%20SQL%20Injection%20%E2%80%94%20OSCP%20Study%20Summary.md)

**Search tags:** #oscp/clip/pwk-090 #oscp/bok/common-web-application-attacks/file-inclusion #oscp/local-file-inclusion

## Contents

- [Summary](#summary)
- [Interpretation](#interpretation)
- [Exam workflow](#exam-workflow)
- [Commands](#commands)
- [References](#references)

## Summary

- Trace the `LANG` request value through the PHP source to `include($lang . '.php')`; an unrestricted value can change which local file the application processes.
- LFI selects a file already on the server. RFI selects a remote URL and depends on PHP configuration; disabling remote URL inclusion does not remove LFI.
- The lesson’s `%00` suffix truncation and log-poisoning chain depend on obsolete PHP behavior and are intentionally not copy-ready. Do not apply them to current systems.
- Validate the data flow with normal language values, source inspection, and PHP configuration evidence; report file inclusion separately from path traversal or code execution.

## Interpretation

- The vulnerability is the flow from untrusted `LANG` data into the argument to `include`, with `.php` appended; a fixed `en`/`fr` allow-list would prevent arbitrary path selection.
- RFI requires URL wrappers/configuration that allow remote includes; LFI can remain even when remote inclusion is disabled.
- The old PHP null-byte trick applied only before PHP 5.3; PHP 7.4 deprecated `allow_url_include`. Do not carry the legacy technique into a modern assessment.
- A file-read response alone is not proof of PHP code execution. Establish the exact sink and evidence before describing impact.

## Exam workflow

1. Record the normal response for `LANG=en` or `LANG=fr`, then inspect the PHP source to see whether the request value reaches an `include()` path.
2. Check whether the application restricts values to a fixed allow-list and whether it appends a suffix such as `.php`.
3. Distinguish local paths from remote URLs; review PHP/web-server configuration for remote inclusion, noting CLI settings may differ from the web service.
4. In an authorized lab, test one harmless expected value at a time and compare the response/error with the baseline. Do not use the historical null-byte or log-poisoning chain as a current exam command.
5. Record the parameter, source line, configuration, and observed result; do not claim code execution from an inclusion error or file read alone.

## Commands
**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

These checks inspect the lab source and verify normal request/configuration behavior; replace the host/path with an authorized application.

```bash
php -v
php -i | grep -i allow_url_include
curl -i -G 'http://192.0.2.10/guestbook/index.php' --data-urlencode 'LANG=en'
```

`php -i` reports command-line settings, which may differ from the web server. `LANG=en` is a normal baseline value, not an exploit string. The historical null-byte and log-poisoning requests are not reproduced.


## References

- [“Gain an understanding of File Inclusion vulnerabilities,” “Understand how to leverage Local File Inclusion (LFI) to obtain code execution,” and “Learn how to perform Remote File Inclusion (RFI) attacks”](https://help.offsec.com/hc/en-us/articles/38543335188756-OSCP-Body-of-knowledge)
- [OWASP directory traversal and file include testing](https://wstg.owasp.org/v4.2/4-Web_Application_Security_Testing/05-Authorization_Testing/01-Testing_Directory_Traversal_File_Include/)
- [OWASP local file inclusion testing](https://wstg.owasp.org/v4.2/4-Web_Application_Security_Testing/07-Input_Validation_Testing/11.1-Testing_for_Local_File_Inclusion/)
- [OffSec OSCP+ Body of Knowledge](https://help.offsec.com/hc/en-us/articles/38543335188756-OSCP-Body-of-knowledge)
- [Current OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)

[← Web Application Attacks](089%20-%20Web%20Application%20Attacks%20%E2%80%94%20Stored%20Cross-Site%20Scripting.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [SQL Injection →](091%20-%20SQL%20Injection%20%E2%80%94%20OSCP%20Study%20Summary.md)
