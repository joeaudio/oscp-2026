---
title: "Windows Weak Services — OSCP Study Summary"
clip: pwk-084
tags:
  - oscp/pwk-video
  - oscp/windows-weak-services
---
# Windows Weak Services — OSCP Study Summary

[← Windows SYSTEM](083%20-%20Windows%20SYSTEM%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Linux Weak Services →](085%20-%20Linux%20Weak%20Services%20%E2%80%94%20OSCP%20Study%20Summary.md)

**Search tags:** #oscp/clip/pwk-084 #oscp/bok/windows-privilege-escalation #oscp/windows-weak-services

## Contents

- [Summary](#summary)
- [Interpretation](#interpretation)
- [Exam workflow](#exam-workflow)
- [Commands](#commands)
- [References](#references)

## Summary

- [[03 - BOK Objective Study Guide#hijack-service-binaries-abuse-privileges-to-execute-code-as-privileged-user-accounts|Hijack service binaries; abuse privileges to execute code as privileged user accounts]]
- A service binary writable by a low-privilege account is a direct escalation lead only if the service runs with higher privileges and will execute the replaced file. Confirm all three facts: exact image path, effective write access, and service account/trigger. **Status: BOK-relevant; replacement payload is lab-only.**
- **Find service image/account:** the Services console shows service `ScsiAccess` running `ScsiAccess.exe` under `C:\Program Files\Photodex\ProShow Producer` as Local System. `sc qc ScsiAccess` is a concise command-line check; it is an illustrative alternative, not shown in this video.
- **Check the exact file ACL:** `icacls scsiaccess.exe` shows `Everyone` with full control in the lab. A directory being writable is not enough unless it permits replacing/altering the binary or an earlier path component.
- **Build/obtain a lab replacement:** the video compiles a small Windows program that adds `lowpriv` to local Administrators. Use the lab payload in the detailed lesson note only in an isolated, authorized VM.

## Interpretation

- **Verify the effect independently:** user membership changes after the restart. Service startup reports failure, but the program has already run. A failed service state does not prove the payload did not execute.

## Exam workflow

1. **Find service image/account:** the Services console shows `ScsiAccess` running `ScsiAccess.exe` under `C:\Program Files\Photodex\ProShow Producer` as Local System. `sc qc ScsiAccess` is a concise command-line check; it is an illustrative alternative, not shown in this video.
2. **Check the exact file ACL:** `icacls scsiaccess.exe` shows `Everyone` with full control in the lab. A directory being writable is not enough unless it permits replacing/altering the binary or an earlier path component.
3. **Build/obtain a lab replacement:** the video compiles a small Windows program that adds `lowpriv` to local Administrators. Use the lab payload in the detailed lesson note only in an isolated, authorized VM.
4. **Replace, then wait for a privileged trigger:** the video moves the original aside and copies the replacement into the same name/path. Administrator restarts the service.
5. **Verify the effect independently:** user membership changes after the restart. Service startup reports failure, but the program has already run. A failed service state does not prove the payload did not execute.

## Commands
**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

These read-only checks correspond to the lesson’s ScsiAccess service and Photodex lab path:

```cmd
whoami /all
sc qc ScsiAccess
icacls "C:\Program Files\Photodex\ProShow Producer\ScsiAccess.exe"
```

`whoami /all` establishes the current account/groups; `sc qc` identifies the service binary path and run account; `icacls` checks the exact file ACL. On another host, substitute the service and path found during enumeration. Replace or restart a service binary only in an authorized isolated lab; an administrator triggers the service in the video.


## References

- [OffSec BOK](https://help.offsec.com/hc/en-us/articles/38543335188756-OSCP-Body-of-knowledge)
- [Microsoft `icacls`](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/icacls)
- [Microsoft `sc qc`](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/sc-query)
- [Current OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)

[← Windows SYSTEM](083%20-%20Windows%20SYSTEM%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Linux Weak Services →](085%20-%20Linux%20Weak%20Services%20%E2%80%94%20OSCP%20Study%20Summary.md)
