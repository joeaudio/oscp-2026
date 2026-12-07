---
title: "Nmap — OSCP Study Summary"
clip: pwk-034
tags:
  - oscp/active-recon
  - oscp/nmap
  - oscp/port-scanning
  - oscp/service-enumeration
---
# Nmap — OSCP Study Summary

[← Network Implication](033%20-%20Network%20Implication%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Traffic Accountability →](035%20-%20Traffic%20Accountability%20%E2%80%94%20OSCP%20Study%20Summary.md)

**Search tags:** #oscp/clip/pwk-034 #oscp/bok/information-gathering/active #oscp/active-recon #oscp/nmap #oscp/port-scanning #oscp/service-enumeration

## Contents

- [Summary](#summary)
- [Interpretation](#interpretation)
- [Exam workflow](#exam-workflow)
- [Commands](#commands)
- [References](#references)

## Summary

- Use Nmap during active reconnaissance to turn authorized IPs into a prioritized list of hosts, open ports, and services.
- Scan in stages: discover hosts, check common ports, expand coverage when justified, then identify services on open ports.
- Save output and use each result to decide the next check; a port number or banner is a lead, not proof of a vulnerable service.
- Nmap’s `/usr/share/nmap/nmap-services` maps service names to ports and protocols; its frequency data informs Nmap’s default port selection.

## Interpretation

- `open`: a service responded; identify it and perform focused enumeration.
- `closed`: the host responded, but no service is listening on that port.
- `filtered`: filtering prevents Nmap from determining the state.
- UDP `open|filtered`: silence cannot distinguish an open service from filtering; use a protocol-specific query.
- `--top-ports 1000` is a fast common-port pass, not full coverage; `-p-` checks all TCP ports and costs more time and probes.
- A service listed for a port (for example, SSH on TCP/22) is only a convention; confirm the service with version detection and protocol checks.

## Exam workflow

Replace the reserved example range and IP with the assigned in-scope target(s). If the exam gives you one target, skip subnet discovery.

### 1. Discover hosts in an authorized range

```bash
nmap -sn -n -T3 -oA scans/hosts 192.0.2.0/24
```

Review responsive IPs. No response does not prove a host is down; discovery probes may be filtered. Continue with the assigned target or responsive in-scope hosts.

### 2. Scan common TCP ports

```bash
nmap -sS -n --top-ports 1000 -T3 --reason -oA scans/common 192.0.2.10
```

Record open ports and reasons. This is a fast first pass, not full coverage. Move the open port numbers into the service scan. If the objective or evidence requires broader coverage, run the full TCP scan next.

### 3. Expand to all TCP ports when needed

```bash
nmap -sS -Pn -n -p- -T3 --reason -oA scans/all-tcp 192.0.2.10
```

Check for additional open ports and add them to the service scan. This checks ports 1–65535 and takes longer. `-Pn` skips host discovery when the host is known up or discovery probes are filtered.

### 4. Identify services on the open ports

```bash
nmap -sV --version-light -n -p 22,80,445 -T3 -oA scans/services 192.0.2.10
```

Replace `22,80,445` with ports found in steps 2–3. Use service/version results to select focused enumeration, such as web checks for HTTP or SMB enumeration for port 445. Verify banners and versions before treating them as vulnerability evidence.

### 5. Follow the service evidence

Use the service-specific cheat sheet linked below. Record the command, useful output, what it establishes, and the next check. If scanning UDP, start with relevant ports and treat `open|filtered` as unresolved until a protocol-specific response clarifies it.

## Commands
**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

Replace `192.0.2.0/24` and `192.0.2.10` with authorized targets. Create the output folder once:

```bash
mkdir -p scans
```

**Host discovery**

```bash
nmap -sn -n -T3 -oA scans/hosts 192.0.2.0/24
```

**Common TCP ports; tune the count as needed**

```bash
nmap -sS -n --top-ports 1000 -T3 --reason -oA scans/common 192.0.2.10
nmap -sS -n --top-ports 100 -T3 --reason -oA scans/top100 192.0.2.10
```

**Selected TCP ports or all TCP ports**

```bash
nmap -sS -n -p 22,80,445 -T3 --reason -oA scans/selected 192.0.2.10
nmap -sS -Pn -n -p- -T3 --reason -oA scans/all-tcp 192.0.2.10
```

**Service/version detection on discovered ports**

```bash
nmap -sV --version-light -n -p 22,80,445 -T3 -oA scans/services-light 192.0.2.10
nmap -sV -n -p 22,80,445 -T3 -oA scans/services 192.0.2.10
```

**Focused UDP check when evidence warrants it**

```bash
nmap -sU -n -p 53,123,161 -sV -T3 --reason -oA scans/udp-focused 192.0.2.10
```

**Inspect an NSE script before using it**

```bash
nmap --script-help=smb-protocols
nmap -p 445 --script=smb-protocols -oA scans/smb-protocols 192.0.2.10
```

Run scripts only when the question is specific, the target is in scope, and the current exam rules permit the action.

## References

- [Nmap manual](https://nmap.org/book/man.html)
- [Nmap port selection](https://nmap.org/book/man-port-specification.html)
- [Nmap service and version detection](https://nmap.org/book/man-version-detection.html)
- [OSCP+ Body of Knowledge](https://help.offsec.com/hc/en-us/articles/38543335188756-OSCP-Body-of-knowledge)
- [OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)
- Active Information Gathering cheat sheet
- Detailed Nmap lesson note

[← Network Implication](033%20-%20Network%20Implication%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Traffic Accountability →](035%20-%20Traffic%20Accountability%20%E2%80%94%20OSCP%20Study%20Summary.md)
