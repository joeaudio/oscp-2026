---
title: "Network Sweeping — OSCP Study Summary"
clip: pwk-036
tags:
  - oscp/pwk-video
  - oscp/network-sweeping
---
# Network Sweeping — OSCP Study Summary

[← Traffic Accountability](035%20-%20Traffic%20Accountability%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [OS Discovery →](037%20-%20OS%20Discovery%20%E2%80%94%20OSCP%20Study%20Summary.md)

**Search tags:** #oscp/clip/pwk-036 #oscp/bok/information-gathering/active #oscp/network-sweeping

## Contents

- [Summary](#summary)
- [Interpretation](#interpretation)
- [Exam workflow](#exam-workflow)
- [Commands](#commands)
- [References](#references)

## Summary

- The clip runs `-sn` host discovery, saves grepable results, extracts responsive IPs, sweeps TCP/80 and then the top 20 TCP ports, and recommends deeper scans on service-rich hosts.
- Discovery responses prioritize hosts; nonresponse does not prove a host is absent. If an in-scope host is known, use `-Pn` on **that host** to skip discovery before a focused port scan.
- A small port sweep triages many hosts; revisit interesting hosts with the fuller TCP/UDP workflow in [PWK 29 — Port Scanning](029%20-%20Port%20Scanning%20—%20OSCP%20Study%20Summary.md). `-oG` is legacy; `-oA` saves normal, XML, and grepable output together.

## Interpretation

- `-sn` performs host discovery without a port scan. Silence can reflect filtering, so continue against known assigned targets when appropriate.
- `-p 80` checks only TCP/80 by default; it can quickly find web-service candidates across an in-scope range but does not identify the application or vulnerability.
- `--top-ports 20` checks Nmap's 20 most common ports. Use the sweep to prioritize hosts, then scan interesting hosts more deeply.
- `-oG` is legacy grepable output. `-oA` creates normal, XML, and grepable output; prefer the normal/XML files for durable evidence.

## Exam workflow

1. **Discover responding hosts in a confirmed in-scope range:**

   ```bash
   mkdir -p scans
   nmap -sn -n -T3 -oA scans/host-sweep 192.0.2.0/24
   ```

Replace the documentation range with the assigned subnet. `-sn` skips port scanning, `-n` skips DNS, `-T3` uses moderate timing, and `-oA` saves results.

2. **Extract responsive addresses for review:**

   ```bash
   awk '/Status: Up/ { print $2 }' scans/host-sweep.gnmap
   ```

This reads Nmap's grepable output and prints hosts marked up. A nonresponse is not proof the host is down.

3. **Sweep TCP/80 across the same authorized range:**

   ```bash
   nmap -sT -n -p 80 -T3 --reason -oA scans/web-sweep 192.0.2.0/24
   ```

Review which hosts report TCP/80 open; this identifies candidates, not web application details.

4. **Optionally triage the 20 most common TCP ports, then deeply scan interesting hosts** using [PWK 29](029%20-%20Port%20Scanning%20—%20OSCP%20Study%20Summary.md). Keep scope and traffic impact in view.

## Commands
**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

The clip demonstrates Nmap host discovery, grepable output, a TCP/80 sweep, and a top-20 TCP sweep. These examples use documentation ranges; replace them only with authorized scope.

### Host discovery

```bash
nmap -sn -n -T3 -oA scans/host-sweep 192.0.2.0/24
awk '/Status: Up/ { print $2 }' scans/host-sweep.gnmap
```

`-sn` discovers hosts without port scanning. `-oA` saves normal, XML, and legacy grepable output; `awk` prints hosts marked up. Silence is not proof of absence.

### TCP/80 sweep

```bash
nmap -sT -n -p 80 -T3 --reason -oA scans/web-sweep 192.0.2.0/24
```

### Top 20 TCP ports

```bash
nmap -sT -n --top-ports 20 -T3 --reason -oA scans/top20 192.0.2.0/24
```

Review open ports, then use the staged per-host workflow in PWK 29 for interesting systems. Replace the documentation range with assigned scope.


## References

- [active information-gathering BOK objective](https://help.offsec.com/hc/en-us/articles/38543335188756-OSCP-Body-of-knowledge)
- [Nmap host discovery](https://nmap.org/book/man-host-discovery.html)
- [Nmap port selection](https://nmap.org/book/man-port-specification.html)
- [Nmap output](https://nmap.org/book/man-output.html)
- [Current OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)

[← Traffic Accountability](035%20-%20Traffic%20Accountability%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [OS Discovery →](037%20-%20OS%20Discovery%20%E2%80%94%20OSCP%20Study%20Summary.md)
