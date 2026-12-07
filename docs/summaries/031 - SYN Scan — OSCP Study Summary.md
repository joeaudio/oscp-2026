---
title: "SYN Scan — OSCP Study Summary"
clip: pwk-031
tags:
  - oscp/pwk-video
  - oscp/syn-scan
---
# SYN Scan — OSCP Study Summary

[← Connect Scan](030%20-%20Connect%20Scan%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [UDP Scan →](032%20-%20UDP%20Scan%20%E2%80%94%20OSCP%20Study%20Summary.md)

**Search tags:** #oscp/clip/pwk-031 #oscp/bok/information-gathering/active #oscp/syn-scan

## Contents

- [Summary](#summary)
- [Interpretation](#interpretation)
- [Exam workflow](#exam-workflow)
- [Commands](#commands)
- [References](#references)

## Summary

- A SYN scan sends a SYN and interprets the response without completing the TCP handshake: SYN/ACK suggests open and RST suggests closed.
- SYN/ACK suggests **open**; RST suggests **closed**. The scanner does not complete the three-way handshake. A SYN scan can still be detected.
- Silence or filtering does not prove closed. A SYN scan is not “stealth”; firewalls and monitoring can log or detect the probe.
- The clip is conceptual; the Nmap command below is a documented practical example for assigned scope.

## Interpretation

- SYN/ACK indicates an open TCP port; RST indicates a closed port; silence may mean filtering or packet loss.
- The scanner sends SYN and observes the reply without completing the TCP handshake. This reduces connection completion, not detectability.
- Nmap's `-sS` selects a SYN scan and generally needs raw-packet privileges. If unavailable, use a TCP connect scan (`-sT`) instead.

## Exam workflow

1. **Confirm the target and selected ports are in scope.** Create an output directory before scanning.
2. **Run a bounded SYN scan:**

   ```bash
   mkdir -p scans
   sudo nmap -sS -n -p 22,80,443 -T3 --reason -oA scans/syn-selected 192.0.2.10
   ```

Replace the documentation IP/ports with assigned values. `-sS` sends SYN probes, `-n` skips DNS, `-p` limits ports, `-T3` uses moderate timing, `--reason` reports the basis for each state, and `-oA` saves output.

3. **Interpret the reply:** SYN/ACK suggests open, RST suggests closed, and no reply is unresolved/possibly filtered. The incomplete handshake does not make the scan undetectable.

4. **Follow open ports with service detection** and use service-specific enumeration; do not infer a vulnerability from TCP state alone.

## Commands
**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

The clip explains SYN-scan behavior but shows no command. This supplemental Nmap syntax is documented and Nmap is named in OffSec's current Exam Guide.

### Bounded TCP SYN scan

```bash
nmap -sS -n -p 22,80,443 -T3 --reason -oA scans/syn-selected 192.0.2.10
```

Replace the documentation IP and ports with authorized values. `-sS` selects SYN scanning; `-n` avoids DNS; `-p` selects ports; `-T3` uses moderate timing; `--reason` explains reported states; `-oA` saves results. Use `sudo` when raw-packet privileges are required; otherwise choose `-sT`.


## References

- [BOK](https://help.offsec.com/hc/en-us/articles/38543335188756-OSCP-Body-of-knowledge)
- [Nmap SYN scan reference](https://nmap.org/book/synscan.html)
- [Current OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)

[← Connect Scan](030%20-%20Connect%20Scan%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [UDP Scan →](032%20-%20UDP%20Scan%20%E2%80%94%20OSCP%20Study%20Summary.md)
