---
title: "SMB NSE Scripts — OSCP Study Summary"
clip: pwk-042
tags:
  - oscp/pwk-video
  - oscp/smb-nse-scripts
---
# SMB NSE Scripts — OSCP Study Summary

[← Enum4Linux](041%20-%20Enum4Linux%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [SMTP Enumeration →](043%20-%20SMTP%20Enumeration%20%E2%80%94%20OSCP%20Study%20Summary.md)

**Search tags:** #oscp/clip/pwk-042 #oscp/bok/information-gathering/active #oscp/smb-nse-scripts

## Contents

- [Summary](#summary)
- [Interpretation](#interpretation)
- [Exam workflow](#exam-workflow)
- [Commands](#commands)
- [References](#references)

## Summary

- The clip runs `smb-enum-users` to test anonymous account enumeration, then an old `smb-check-vulns` script that flags MS08-067 on the vulnerable lab host. Treat both outputs as host-specific evidence; the vulnerability script syntax shown is legacy.
- Treat vulnerability-script output as a lead: corroborate the service/version and patch state before choosing an exploit. A scanner result is not proof of reliable exploitability.
- The clip’s `smb-check-vulns` script and `unsafe=1` option are from an old Nmap release and a deliberately vulnerable lab. Do not present that command as current exam syntax.

## Interpretation

- `smb-enum-users` tests whether user names can be enumerated over SMB/RPC. If it returns names, record them for authorized follow-up; a blank result is not proof that the host has no users.
- The demonstrated `smb-check-vulns` reported MS08-067 on a specific Windows lab host. This historical result says nothing about another host; verify any suspected vulnerability independently.
- Ports 139/445 being open is service evidence, not a vulnerability finding. Select a focused check from the observed SMB version/configuration and stay within target scope.

## Exam workflow

1. Confirm from the authorized port scan that TCP/139 or TCP/445 is open.
2. Run the focused user-enumeration check and save its output:

   ```bash
   nmap -n -p 445 --script smb-enum-users -oN scans/smb-users.txt 192.0.2.10
   ```

Substitute the in-scope host and the SMB port found open. Record returned account names; no output can reflect access restrictions.
3. Select one next check based on the evidence (for example, list shares or verify an identified SMB version). Avoid broad vulnerability checks without a specific reason.
4. Corroborate a vulnerability lead against product/version and patch evidence before selecting a lab exploit. The video’s MS08-067 result is specific to its old lab image.

## Commands
**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

The source demonstrates `smb-enum-users`; this copy adds output capture and avoids an unnecessary scan of both SMB ports. Replace the documentation IP and port with the authorized host and observed open port. Confirm tool permissions for the assessment.

```bash
nmap -n -p 445 --script smb-enum-users -oN scans/smb-users.txt 192.0.2.10
```

The video also runs this legacy command against a lab host:

```bash
nmap -p 139,445 --script=smb-check-vulns --script-args=unsafe=1 192.0.2.10
```

This is **legacy lab-only syntax**: `smb-check-vulns` is not a current script to rely on, and `unsafe=1` enables intrusive checks. Do not run it against real systems. Check the installed script list with `nmap --script-help 'smb-*'`, then read the specific script documentation before selecting a supported, narrowly scoped check.


## References

- [OffSec OSCP+ Body of Knowledge](https://help.offsec.com/hc/en-us/articles/38543335188756-OSCP-Body-of-knowledge)
- [Nmap script reference](https://nmap.org/nsedoc/scripts/smb-enum-users.html)
- [Nmap script documentation](https://nmap.org/nsedoc/)
- [Current OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)

[← Enum4Linux](041%20-%20Enum4Linux%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [SMTP Enumeration →](043%20-%20SMTP%20Enumeration%20%E2%80%94%20OSCP%20Study%20Summary.md)
