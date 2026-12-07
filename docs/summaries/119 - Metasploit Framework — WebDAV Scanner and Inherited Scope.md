---
title: "Metasploit Framework — WebDAV Scanner and Inherited Scope"
clip: pwk-119
tags:
  - oscp/pwk-video
  - oscp/webdav-modules
---
# Metasploit Framework — WebDAV Scanner and Inherited Scope

[← Metasploit: SMB Enumeration and Global Options](118%20-%20Metasploit%20Framework%20%E2%80%94%20SMB%20Enumeration%20and%20Global%20Options.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Metasploit: Database Workspaces and Scan Results →](120%20-%20Metasploit%20Framework%20%E2%80%94%20Database%20Workspaces%20and%20Scan%20Results.md)

**Search tags:** #oscp/clip/pwk-119 #oscp/bok/metasploit-framework #oscp/webdav-modules

## Contents

- [Summary](#summary)
- [Interpretation](#interpretation)
- [Exam workflow](#exam-workflow)
- [Commands](#commands)
- [References](#references)

## Summary

- The lesson runs `auxiliary/scanner/http/webdav_scanner` and reports hosts where WebDAV is enabled; it inherits global `RHOSTS` and `THREADS` from the prior module.
- The important operational lesson is scope carry-over: `show options` can expose a stale 55-host lab range even after selecting a new module.
- Inspect and explicitly set the intended target before running any scanner. A WebDAV finding indicates a service capability, not a vulnerability or writable directory.
- The video uses Metasploit against a range; treat it as lab-only and follow current exam limits before any module run.

## Interpretation

- A global target value can silently broaden a later module's scope. Prefer module-local `set RHOSTS` and confirm with `show options` immediately before `run`.
- WebDAV being enabled does not prove anonymous access, write permission, or exploitable configuration; those require separate authorized checks.

## Exam workflow

1. Confirm the single host is authorized and HTTP/HTTPS is reachable; check current exam permission for Metasploit.
2. Select `auxiliary/scanner/http/webdav_scanner`, inspect its description and options, and set `RHOSTS` explicitly to that host.
3. Review `show options` to ensure no inherited range or unexpected thread setting remains, then run only if permitted.
4. Record whether the scanner reports WebDAV. Validate access level separately; do not infer write access from service detection.
5. Clear inherited global target settings after the lab and verify scope before selecting another module.

## Commands
**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

**Single-host lab workflow:** the clip inherits a 55-host range from earlier lessons. This example explicitly resets the target to one documentation address; confirm the installed module options and exam rules before `run`.

```text
use auxiliary/scanner/http/webdav_scanner
show options
set RHOSTS 192.0.2.10
show options
run
```

`192.0.2.10` is a documentation address; replace it with one authorized lab host. Check for inherited values before execution. A WebDAV response identifies service behavior, not directory write permission.


## References

- [Current OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)

[← Metasploit: SMB Enumeration and Global Options](118%20-%20Metasploit%20Framework%20%E2%80%94%20SMB%20Enumeration%20and%20Global%20Options.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Metasploit: Database Workspaces and Scan Results →](120%20-%20Metasploit%20Framework%20%E2%80%94%20Database%20Workspaces%20and%20Scan%20Results.md)
