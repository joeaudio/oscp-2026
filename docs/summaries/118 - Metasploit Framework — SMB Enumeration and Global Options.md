---
title: "Metasploit Framework — SMB Enumeration and Global Options"
clip: pwk-118
tags:
  - oscp/pwk-video
  - oscp/smb-modules
---
# Metasploit Framework — SMB Enumeration and Global Options

[← Metasploit: SNMP Enumeration](117%20-%20Metasploit%20Framework%20%E2%80%94%20SNMP%20Enumeration.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Metasploit: WebDAV Scanner and Inherited Scope →](119%20-%20Metasploit%20Framework%20%E2%80%94%20WebDAV%20Scanner%20and%20Inherited%20Scope.md)

**Search tags:** #oscp/clip/pwk-118 #oscp/bok/metasploit-framework #oscp/smb-modules

## Contents

- [Summary](#summary)
- [Interpretation](#interpretation)
- [Exam workflow](#exam-workflow)
- [Commands](#commands)
- [References](#references)

## Summary

- `auxiliary/scanner/smb/smb_version` checks SMB service/version and OS details on hosts with reachable SMB; it does not establish exploitability.
- The clip sets `RHOSTS` and `THREADS`, runs the version scanner, then uses `setg` to retain values for later modules. Global `RHOSTS` can unintentionally carry scope into subsequent modules.
- Use one authorized host and inspect `show options` before running. Clear global values when finished; verify each later module's target scope independently.
- A service/version result is a lead for focused SMB enumeration and vulnerability research, not proof that a specific exploit applies.

## Interpretation

- `set` applies a value in the current module context; `setg` persists it globally and can silently affect later modules. Prefer module-local `set` for clear scope.
- `unsetg RHOSTS` and `unsetg THREADS` remove these global values; check `show options` after switching modules.
- The lesson proceeds to a WebDAV scanner, but each new scanner needs a fresh scope and permission check.

## Exam workflow

1. Confirm the single target is in scope and SMB is relevant; select `auxiliary/scanner/smb/smb_version`.
2. Run `show options`, set `RHOSTS` to one authorized host and a low thread count, then inspect the options again.
3. Run only if the current exam guide permits Metasploit against that target. Record reported SMB/OS details and corroborate with another allowed source.
4. Prefer module-local `set` over `setg`. If using global values in a lab, remove them afterward and verify the next module's target fields before execution.
5. Use version results to choose focused SMB enumeration; do not jump from a banner directly to an exploit.

## Commands
**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

**Single-host lab example:** the course scans a range using multiple threads; this uses one documentation address and one worker. It is not a claim that Metasploit is permitted against an exam target.

```text
use auxiliary/scanner/smb/smb_version
show options
set RHOSTS 192.0.2.10
set THREADS 1
show options
run
```

`192.0.2.10` is a documentation address; substitute one authorized lab host. Expected output is SMB service/version or OS details if the service responds. Confirm the current Exam Guide before any Metasploit run.

The clip demonstrates global persistence. If you set global values in a lab, remove them when finished:

```text
unsetg RHOSTS
unsetg THREADS
show options
```

Check each following module's options before running; global target settings can otherwise carry to an unintended host.


## References

- [Current OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)

[← Metasploit: SNMP Enumeration](117%20-%20Metasploit%20Framework%20%E2%80%94%20SNMP%20Enumeration.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Metasploit: WebDAV Scanner and Inherited Scope →](119%20-%20Metasploit%20Framework%20%E2%80%94%20WebDAV%20Scanner%20and%20Inherited%20Scope.md)
