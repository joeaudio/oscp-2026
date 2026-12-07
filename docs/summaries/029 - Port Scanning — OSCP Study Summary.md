---
title: "Port Scanning — OSCP Study Summary"
clip: pwk-029
tags:
  - oscp/pwk-video
  - oscp/port-scanning
---
# Port Scanning — OSCP Study Summary

[← Zone Transfers](028%20-%20Zone%20Transfers%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Connect Scan →](030%20-%20Connect%20Scan%20%E2%80%94%20OSCP%20Study%20Summary.md)

**Search tags:** #oscp/clip/pwk-029 #oscp/bok/information-gathering/active #oscp/port-scanning

## Contents

- [Summary](#summary)
- [Interpretation](#interpretation)
- [Exam workflow](#exam-workflow)
- [Commands](#commands)
- [References](#references)

## Summary

- Port scanning checks an authorized host for open TCP/UDP ports; use results to identify services and select further enumeration. PWK 29 is an introductory definition, so the staged Nmap commands below are supplemental.
- Scan in stages to control time and traffic: common TCP ports first, all TCP ports when coverage needs it, then version detection on discovered ports; check UDP ports selectively.
- `open` means a response accepted the probe; `closed` means the host responded but no service accepted it; `filtered`/silence is unresolved. A port number alone does not identify a vulnerable service.
- This introduction names Nmap and Masscan but provides no command. Nmap examples below are practical supplements; Nmap is explicitly named in OffSec's current Exam Guide.

## Interpretation

- Start from an in-scope IP. Save raw scan output so later service checks can be tied to the exact target and command.
- Keep broad coverage deliberate: an all-port TCP scan takes longer than a common-port pass; use results to select service/version probes.
- UDP silence often leaves a port `open|filtered`; use a protocol-specific request or focused version probe before treating it as open.
- Use the observed port state to choose the next step, not as proof of a vulnerability.

## Exam workflow

1. **Prepare output storage and scan common TCP ports:**

   ```bash
   mkdir -p scans
   nmap -sT -n -T3 --top-ports 1000 --reason -oA scans/tcp-common 192.0.2.10
   ```

Replace the documentation IP with an assigned target. `-sT` performs a TCP connect scan, `-n` skips DNS, `-T3` uses moderate timing, `--reason` explains observed states, and `-oA` saves three output formats.

2. **Expand TCP coverage if needed:**

   ```bash
   nmap -sT -Pn -n -p- -T3 --reason -oA scans/tcp-all 192.0.2.10
   ```

`-p-` checks TCP ports 1–65535; this costs more time and traffic. `-Pn` skips host discovery when the authorized host is known up or discovery probes are filtered.

3. **Identify services on only the ports found:**

   ```bash
   nmap -sV --version-light -n -p 22,80,445 -T3 -oA scans/tcp-services 192.0.2.10
   ```

Replace `22,80,445` with discovered ports. Use returned service/version clues to select focused enumeration; verify banners before relying on them.

4. **Check UDP selectively when evidence warrants it:**

   ```bash
   nmap -sU -n -p 53,161 -sV --reason -oA scans/udp-focused 192.0.2.10
   ```

UDP scans can be slow and silence may be inconclusive. Follow up with protocol-specific queries for relevant ports.

## Commands
**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

PWK 29 contains no runnable scan command; its transcript only defines port scanning and names Nmap/Masscan. These Nmap examples are supplemental staged recipes, use an authorized assigned target, and follow the current Exam Guide.

### Common TCP ports

```bash
mkdir -p scans
nmap -sT -n -T3 --top-ports 1000 --reason -oA scans/tcp-common 192.0.2.10
```

### Full TCP range when needed

```bash
nmap -sT -Pn -n -p- -T3 --reason -oA scans/tcp-all 192.0.2.10
```

### Service/version checks on discovered ports

```bash
nmap -sV --version-light -n -p 22,80,445 -T3 -oA scans/tcp-services 192.0.2.10
```

### Focused UDP check

```bash
nmap -sU -n -p 53,161 -sV --reason -oA scans/udp-focused 192.0.2.10
```

Replace `192.0.2.10` and port lists with authorized values. `-oA` stores normal, XML, and grepable output. Keep a separate basename per scan stage.


## References

- [Nmap manual](https://nmap.org/book/man.html)
- [Nmap port selection](https://nmap.org/book/man-port-specification.html)
- [OffSec OSCP+ Body of Knowledge](https://help.offsec.com/hc/en-us/articles/38543335188756-OSCP-Body-of-knowledge)
- [Current OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)

[← Zone Transfers](028%20-%20Zone%20Transfers%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Connect Scan →](030%20-%20Connect%20Scan%20%E2%80%94%20OSCP%20Study%20Summary.md)
