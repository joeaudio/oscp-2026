---
title: "UDP Scan — OSCP Study Summary"
clip: pwk-032
tags:
  - oscp/pwk-video
  - oscp/udp-scan
---
# UDP Scan — OSCP Study Summary

[← SYN Scan](031%20-%20SYN%20Scan%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Network Implication →](033%20-%20Network%20Implication%20%E2%80%94%20OSCP%20Study%20Summary.md)

**Search tags:** #oscp/clip/pwk-032 #oscp/bok/information-gathering/active #oscp/udp-scan

## Contents

- [Summary](#summary)
- [Interpretation](#interpretation)
- [Exam workflow](#exam-workflow)
- [Commands](#commands)
- [References](#references)

## Summary

- Probe UDP/160–165 with Netcat and compare its output with Wireshark: closed ports send ICMP unreachable, while silent ports cannot be distinguished as open versus filtered.
- An ICMP port-unreachable response supports **closed**. Silence cannot distinguish **open** from **filtered**; the lab's Netcat labels silent UDP/161 “open,” which is not conclusive.
- UDP scanning is slow and prone to false positives when ICMP is filtered. Start with relevant ports and verify with a protocol-aware query.
- Record the exact response and uncertainty. See the Active Information Gathering command sheet.

## Interpretation

- UDP has no TCP-style handshake. A UDP response can establish a service is present; ICMP port-unreachable indicates the port is closed for that probe.
- No response is ambiguous: the service may be open and silent, or a firewall/router may drop packets. Netcat's “open” output for silent port 161 is not proof.
- Keep probes scoped and narrow. Follow likely services with a protocol-specific request or a targeted Nmap version probe.

## Exam workflow

1. **Select only in-scope UDP ports with a reason to check.** For the source's lab range:

   ```bash
   nc -unvv -w 1 -z 192.0.2.10 160-165
   ```

Replace the documentation IP and range. `-u` selects UDP, `-n` skips lookups, `-vv` reports status, `-w 1` bounds the wait, and `-z` sends no application data. This source lab method can mislabel silence as open.

2. **Interpret response packets.** ICMP port-unreachable supports closed. No response remains `open|filtered`; save it as unresolved, not confirmed open.

3. **Use Nmap for current exam scanning and follow-up:**

   ```bash
   nmap -sU -sV -n -p 161 --reason -oA scans/udp-161 192.0.2.10
   ```

Replace the IP/port with authorized values. `-sU` selects UDP, `-sV` sends service probes, and `--reason` reports why Nmap assigned the state. A protocol response can identify the service; `open|filtered` still needs follow-up.

4. **Record uncertainty and continue only with scoped, service-specific checks.**

## Commands
**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

The Netcat command reproduces the bounded lab probe. Use Nmap's documented UDP scan in exam work; silence must remain inconclusive.

### Netcat UDP probe — lab method

```bash
nc -unvv -w 1 -z 192.0.2.19 160-165
```

This is the lab's target/range; replace it only with explicitly authorized values. `-u` selects UDP, `-n` skips lookups, `-vv` shows verbose state, `-w 1` bounds waiting, and `-z` avoids application data. A silent response does not prove the port is open.

### Nmap UDP service check

```bash
nmap -sU -sV -n -p 161 --reason -oA scans/udp-161 192.0.2.10
```

Replace the documentation host/port with a scoped target. `-sV` adds protocol probes that may identify a silent service; retain `open|filtered` as unresolved when no response clarifies it.


## References

- [Nmap UDP scan reference](https://nmap.org/book/scan-methods-udp-scan.html)
- [OffSec OSCP+ Body of Knowledge](https://help.offsec.com/hc/en-us/articles/38543335188756-OSCP-Body-of-knowledge)
- [Current OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)

[← SYN Scan](031%20-%20SYN%20Scan%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Network Implication →](033%20-%20Network%20Implication%20%E2%80%94%20OSCP%20Study%20Summary.md)
