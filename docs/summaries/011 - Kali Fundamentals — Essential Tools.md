---
title: "Kali Fundamentals — Essential Tools"
clip: pwk-011
tags:
  - oscp/pwk-video
  - oscp/kali-fundamentals
---
# Kali Fundamentals — Essential Tools

[← Scenario 2](010%20-%20Scenario%202%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Netcat →](012%20-%20Netcat%20%E2%80%94%20OSCP%20Study%20Summary.md)

**Search tags:** #oscp/clip/pwk-011 #oscp/kali-fundamentals

## Contents

- [Summary](#summary)
- [Interpretation](#interpretation)
- [Exam workflow](#exam-workflow)
- [Commands](#commands)
- [References](#references)

## Summary

- Choose the tool from the evidence question: Netcat opens a direct TCP/UDP connection or listener; Wireshark inspects packets captured from an interface or saved capture file.
- A connection test answers whether a TCP endpoint responds; a packet capture helps explain traffic already observed on a network. Neither result alone proves a vulnerability.
- This is an orientation clip. Follow the linked Netcat and packet-analysis lessons for the actual commands and workflows.

## Interpretation

- **Use Netcat for a direct service interaction.** It opens a connection and displays returned text; record the exact endpoint and response, then continue with protocol-specific enumeration.
- **Use Wireshark for packet evidence.** Select the correct interface or capture file, apply a display filter to isolate relevant traffic, and inspect the full conversation before inferring what a packet means.
- **Do not confuse connection and capture evidence.** Netcat reports a socket interaction; Wireshark shows packets visible at the capture point. Missing packets can result from capture placement, filtering, or encryption.
- These are tool-selection principles; this short clip demonstrates no command or packet trace. See the linked lesson pages for source-backed execution examples.

## Exam workflow

1. **Ask what evidence is missing.** For a known in-scope host and port, use the Netcat client example below to test whether a TCP connection opens and whether the service returns a greeting.
2. **Choose packet capture when you need traffic detail.** Capture only the authorized interface/host traffic, then filter for the relevant address or port in Wireshark.
3. **Interpret narrowly.** A successful TCP connection proves reachability at that moment; a packet trace proves only what was visible at the capture point. Continue with the service-specific check and document the time and endpoint.

## Commands
**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

The clip names both tools but shows no execution. These supplemental examples illustrate the choice; consult the linked lesson notes for full procedures and current exam restrictions.

**Test an identified TCP service with Netcat:**

```bash
nc -nv -w 3 192.0.2.10 80
```

Replace the documentation IP and port with an authorized endpoint. `-n` skips name lookups, `-v` reports connection status, and `-w 3` sets a three-second timeout. A connection does not identify the application; use its protocol or service-specific enumeration next.

**Inspect an existing capture with Wireshark's CLI:**

```bash
tshark -r capture.pcapng -Y 'ip.addr == 192.0.2.10 && tcp.port == 80'
```

Replace the capture path, IP, and port. `-r` reads a saved capture and `-Y` applies a display filter. Matching packets show traffic present in that file, not all traffic on the network.

- PWK 12 — Netcat overview
- PWK 13 — Banner grabbing
- [Wireshark User's Guide](https://www.wireshark.org/docs/wsug_html/)


## References

- [Current OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)

[← Scenario 2](010%20-%20Scenario%202%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Netcat →](012%20-%20Netcat%20%E2%80%94%20OSCP%20Study%20Summary.md)
