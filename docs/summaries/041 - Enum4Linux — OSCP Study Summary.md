---
title: "Enum4Linux — OSCP Study Summary"
clip: pwk-041
tags:
  - oscp/pwk-video
  - oscp/enum4linux
---
# Enum4Linux — OSCP Study Summary

[← Null Sessions](040%20-%20Null%20Sessions%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [SMB NSE Scripts →](042%20-%20SMB%20NSE%20Scripts%20%E2%80%94%20OSCP%20Study%20Summary.md)

**Search tags:** #oscp/clip/pwk-041 #oscp/bok/information-gathering/active #oscp/enum4linux

## Contents

- [Summary](#summary)
- [Interpretation](#interpretation)
- [Exam workflow](#exam-workflow)
- [Commands](#commands)
- [References](#references)

## Summary

- Run `enum4linux -v` against the Windows 2000 lab host to enumerate domain/workgroup, anonymous access, OS, users, shares, and password policy while displaying the underlying Samba commands.
- Prioritise returned usernames and shares as leads. Confirm share access separately with `smbclient` and validate user/domain details with [PWK 40 — Null Sessions](040%20-%20Null%20Sessions%20—%20OSCP%20Study%20Summary.md); a listed share is not proof that files are readable.
- The lesson’s Windows 2000 host disclosed users through anonymous RPC. Treat this as a host-specific misconfiguration, not an assumption about modern SMB servers.

## Interpretation

- **Trace the evidence:** `-v` shows which `nmblookup`, `smbclient`, and `rpcclient` requests succeeded or failed; use that to identify a direct follow-up rather than treating the wrapper as a black box.
- **Turn output into next steps:** use a discovered domain/workgroup in focused SMB/RPC queries; check each named share for access; record disclosed usernames for authorized credential testing only.
- **Interpret empty output carefully:** anonymous enumeration may be restricted or an individual sub-check may fail; absence from this output does not prove an account or policy does not exist.
- Corroborate important results with direct [[40 - Null Sessions|rpcclient]] or `smbclient` evidence.

## Exam workflow

1. Confirm the host is in scope and TCP/139 or TCP/445 is open.
2. Run the verbose enumeration shown in the lesson:

   ```bash
   enum4linux -v 192.0.2.10
   ```

Replace the documentation IP with the assigned host. Record the domain/workgroup, null-session result, and exact users and shares returned.
3. Test each reported share separately with `smbclient`; a share name alone does not establish readable access.
4. Verify disclosed users or domain details with focused `rpcclient` queries from [[40 - Null Sessions|PWK 40]]. Use account names only in the authorized credential workflow.
5. Save command/output evidence. If anonymous checks fail, use authenticated enumeration only when authorized credentials are available.

## Commands
**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

The source command is `enum4linux -v`; its verbose trace helps identify the direct SMB/RPC query to repeat or troubleshoot. Substitute an in-scope IP for the documentation address.

```bash
enum4linux -v 192.0.2.10
```

Use focused options when you need one result rather than the broad default. Classic `enum4linux` syntax differs from `enum4linux-ng`; check `enum4linux -h` and confirm tool permissions for the assessment.

```bash
enum4linux -S 192.0.2.10
enum4linux -U 192.0.2.10
enum4linux -P 192.0.2.10
```

`-S` queries shares, `-U` queries users, and `-P` queries password policy. An empty or denied response is not proof that the data does not exist; verify important results with direct SMB/RPC queries.


## References

- [OffSec OSCP+ Body of Knowledge](https://help.offsec.com/hc/en-us/articles/38543335188756-OSCP-Body-of-knowledge)
- [Current OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)

[← Null Sessions](040%20-%20Null%20Sessions%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [SMB NSE Scripts →](042%20-%20SMB%20NSE%20Scripts%20%E2%80%94%20OSCP%20Study%20Summary.md)
