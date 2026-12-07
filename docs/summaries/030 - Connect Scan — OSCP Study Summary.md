---
title: "Connect Scan — OSCP Study Summary"
clip: pwk-030
tags:
  - oscp/pwk-video
  - oscp/connect-scan
---
# Connect Scan — OSCP Study Summary

[← Port Scanning](029%20-%20Port%20Scanning%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [SYN Scan →](031%20-%20SYN%20Scan%20%E2%80%94%20OSCP%20Study%20Summary.md)

**Search tags:** #oscp/clip/pwk-030 #oscp/bok/information-gathering/active #oscp/connect-scan

## Contents

- [Summary](#summary)
- [Interpretation](#interpretation)
- [Exam workflow](#exam-workflow)
- [Commands](#commands)
- [References](#references)

## Summary

- Scan TCP/3385–3395 with Netcat while capturing packets, then compare the results: TCP/3389 completes the handshake and the other tested ports are refused.
- A TCP connect scan completes the three-way handshake when a port accepts the connection. A refusal supports **closed** for that attempt; a timeout may mean filtering or packet loss, not necessarily closed.
- In the lab's 3385–3395 range, TCP/3389 completed the handshake and the other tested ports were refused. Use this pattern only on an authorized target/range.
- An open port is a lead. Identify the service and save the exact target, command, output, and time; see the Active Information Gathering command sheet.

## Interpretation

- TCP handshake: SYN → SYN/ACK → ACK indicates the connection was accepted. A reset/refusal indicates no listener accepted that attempt; a timeout is inconclusive.
- The capture's initial ARP packets are local link-layer resolution, not TCP port results. Filter to TCP before comparing packets with Netcat's port output.
- Netcat's `-z` mode checks connection state without sending application data. Nmap's `-sT` is the exam-appropriate connect-scan option explicitly named in OffSec's guide.

## Exam workflow

1. **Scan a bounded, in-scope TCP range with Nmap:**

   ```bash
   mkdir -p scans
   nmap -sT -n -p 3385-3395 -T3 --reason -oA scans/connect 192.0.2.10
   ```

Replace the documentation IP and port range with authorized values. `-sT` completes TCP connections, `-n` skips lookups, `-p` selects the bounded range, `-T3` uses moderate timing, `--reason` reports why Nmap assigned a state, and `-oA` saves results.

2. **Read the states.** `open` means a connection was accepted; `closed` means the host refused it; `filtered`/timeout means the probe could not determine the state. In the source lab, 3389 was open and neighboring ports were refused.

3. **If you need to understand the handshake,** capture only the same authorized target traffic in Wireshark, apply the display filter `tcp`, and compare the SYN/SYN-ACK/ACK or reset with the scan output. Initial ARP packets are not TCP-port results.

4. **Enumerate the open port next.** Identify its service/version and follow that service's focused workflow; do not treat an open port as a vulnerability.

## Commands
**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

The source uses Netcat to scan this range; Nmap `-sT` is a separate current exam-guide example. Both commands below are restricted to authorized targets.

### Netcat connect check — source lab method

```bash
nc -nvv -w 1 -z 192.0.2.10 3385-3395
```

Replace the documentation IP with the in-scope host. `-n` skips name lookups, `-vv` prints verbose status, `-w 1` sets a one-second wait, and `-z` checks ports without application data. Netcat is not named by the current Exam Guide; do not infer permission from the course demo.

### Nmap TCP connect scan — exam workflow

```bash
nmap -sT -n -p 3385-3395 -T3 --reason -oA scans/connect 192.0.2.10
```

`-sT` performs a full TCP connect, `-p` bounds the range, and `-oA` saves output. Replace the address/range with assigned values. Follow open ports with service detection.


## References

- [Nmap TCP connect reference](https://nmap.org/book/scan-methods-connect-scan.html)
- [OffSec OSCP+ Body of Knowledge](https://help.offsec.com/hc/en-us/articles/38543335188756-OSCP-Body-of-knowledge)
- [Current OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)

[← Port Scanning](029%20-%20Port%20Scanning%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [SYN Scan →](031%20-%20SYN%20Scan%20%E2%80%94%20OSCP%20Study%20Summary.md)
