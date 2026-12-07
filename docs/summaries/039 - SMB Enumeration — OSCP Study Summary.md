---
title: "SMB Enumeration — OSCP Study Summary"
clip: pwk-039
tags:
  - oscp/pwk-video
  - oscp/smb-enumeration
---
# SMB Enumeration — OSCP Study Summary

[← NSE Scripts](038%20-%20NSE%20Scripts%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Null Sessions →](040%20-%20Null%20Sessions%20%E2%80%94%20OSCP%20Study%20Summary.md)

**Search tags:** #oscp/clip/pwk-039 #oscp/bok/information-gathering/active #oscp/smb-enumeration

## Contents

- [Summary](#summary)
- [Interpretation](#interpretation)
- [Exam workflow](#exam-workflow)
- [Commands](#commands)
- [References](#references)

## Summary

- Scan the lab range for open TCP/139 and /445 with Nmap, then use `nbtscan` to map responding IPs to NetBIOS names and possible logged-on users.
- Verify 139/445 and focus on one authorized host. Try the [PWK 40 null-session check](040%20-%20Null%20Sessions%20—%20OSCP%20Study%20Summary.md) only where anonymous access testing is authorized.
- TCP/445 is SMB directly; TCP/139 carries SMB over NetBIOS. A port result identifies a service lead, not a vulnerability.
- `nbtscan` can map legacy NetBIOS names but may return little on modern systems. Nmap is named in the current Exam Guide; `nbtscan` is not named there.

## Interpretation

- Scan only the written in-scope range for TCP/139 and TCP/445, then focus on the hosts with open ports.
- Nmap's `--open` suppresses hosts/ports without open results; save output so the host-to-port mapping is retained.
- `nbtscan` may reveal NetBIOS names or logged-on user hints in legacy environments, but absence of a response is not evidence that SMB is absent.
- Null-session enumeration is a separate check and often fails on modern systems; attempt it only against an authorized host.

## Exam workflow

1. **Find in-scope hosts with SMB ports open:**

   ```bash
   mkdir -p scans
   nmap -n -p 139,445 --open -T3 --reason -oA scans/smb-hosts 192.0.2.0/24
   ```

Replace the documentation range with assigned scope. `-p 139,445` checks SMB/NetBIOS TCP ports, `--open` shows open results only, `-T3` uses moderate timing, and `-oA` saves output.

2. **Optionally map legacy NetBIOS names:**

   ```bash
   nbtscan 192.0.2.0/24
   ```

Use only on the same authorized range. Returned names/user hints are unauthenticated discovery data and may be absent or stale.

3. **Select one host with TCP/445 or 139 open** and continue with a focused SMB check; use [PWK 40](040%20-%20Null%20Sessions%20—%20OSCP%20Study%20Summary.md) only for authorized anonymous access.

4. **Record host, port, tool, and output.** Do not infer vulnerability solely from SMB being available.

## Commands
**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

The clip scans a bounded lab range for TCP/139 and TCP/445, then uses `nbtscan` to map NetBIOS names. These commands use documentation addresses; substitute only assigned scope.

### Find SMB/NetBIOS TCP listeners

```bash
nmap -n -p 139,445 --open -T3 --reason -oA scans/smb-hosts 192.0.2.0/24
```

`-p` selects TCP ports 139 and 445, `--open` filters output to open ports, `-T3` uses moderate timing, and `-oA` saves results. Replace the documentation range with an authorized one.

### NetBIOS name sweep (legacy environments)

```bash
nbtscan 192.0.2.0/24
```

Use only on an authorized range. It may return host names and user hints; modern SMB systems may not respond to NetBIOS queries.


## References

- [OffSec OSCP+ Body of Knowledge](https://help.offsec.com/hc/en-us/articles/38543335188756-OSCP-Body-of-knowledge)
- [nbtscan manual](https://manpages.debian.org/bookworm/nbtscan/nbtscan.1.en.html)

[← NSE Scripts](038%20-%20NSE%20Scripts%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Null Sessions →](040%20-%20Null%20Sessions%20%E2%80%94%20OSCP%20Study%20Summary.md)
