---
title: "Metasploit Framework — Payload Transports and Callback Behavior"
clip: pwk-125
tags:
  - oscp/pwk-video
  - oscp/additional-payloads
---
# Metasploit Framework — Payload Transports and Callback Behavior

[← Metasploit: Meterpreter File Transfer and Shell](124%20-%20Metasploit%20Framework%20%E2%80%94%20Meterpreter%20File%20Transfer%20and%20Shell.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Metasploit: Generate a Windows PE Payload →](126%20-%20Metasploit%20Framework%20%E2%80%94%20Generate%20a%20Windows%20PE%20Payload.md)

**Search tags:** #oscp/clip/pwk-125 #oscp/bok/metasploit-framework #oscp/additional-payloads

## Contents

- [Summary](#summary)
- [Interpretation](#interpretation)
- [Exam workflow](#exam-workflow)
- [Commands](#commands)
- [References](#references)

## Summary

- Payload families change what a session provides and how it communicates: VNC offers graphical access, DNS/HTTPS use different transports, and reverse-TCP-all-ports tries multiple callback ports.
- A reverse payload needs a reachable callback address and a handler configured for the matching payload/transport. Trying many ports creates noise and does not identify firewall policy reliably.
- HTTPS-like encapsulation does not guarantee evasion of inspection; proxies, TLS inspection, protocol validation, and egress controls may block it. Do not infer bypass from a payload name.
- The clip names these families but generates or tests none. Use a payload only when required by an authorized lab and permitted by current exam rules.

## Interpretation

- Match platform/architecture, session type, transport, callback direction, and handler. A mismatch can prevent a session even when a binary runs.
- DNS/HTTPS transports can be compatibility options in an authorized test; they do not guarantee firewall bypass or exam permission.

## Exam workflow

1. Determine the authorized objective and the target's OS/architecture and egress path from evidence.
2. Select the least complex compatible payload and verify its callback address, port, and matching handler.
3. Confirm the technique is allowed by the current Exam Guide; do not use all-ports or alternate transports to evade out-of-scope controls.
4. In a controlled lab, test handler connectivity and resulting session separately; record the network path and result.

## Commands
**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

This clip is conceptual and generates no payload. In an authorized lab, inspect a candidate and its requirements before selecting it:

```text
info windows/meterpreter/reverse_https
```

This example payload name does not prove suitability for a given exploit. HTTPS transport does not guarantee that monitoring or egress controls will allow the connection.


## References

- [Current OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)

[← Metasploit: Meterpreter File Transfer and Shell](124%20-%20Metasploit%20Framework%20%E2%80%94%20Meterpreter%20File%20Transfer%20and%20Shell.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Metasploit: Generate a Windows PE Payload →](126%20-%20Metasploit%20Framework%20%E2%80%94%20Generate%20a%20Windows%20PE%20Payload.md)
