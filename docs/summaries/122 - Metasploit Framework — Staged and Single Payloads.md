---
title: "Metasploit Framework — Staged and Single Payloads"
clip: pwk-122
tags:
  - oscp/pwk-video
  - oscp/payloads
---
# Metasploit Framework — Staged and Single Payloads

[← Metasploit: Match an Exploit and Configure a Payload](121%20-%20Metasploit%20Framework%20%E2%80%94%20Match%20an%20Exploit%20and%20Configure%20a%20Payload.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Metasploit: Meterpreter Session Enumeration →](123%20-%20Metasploit%20Framework%20%E2%80%94%20Meterpreter%20Session%20Enumeration.md)

**Search tags:** #oscp/clip/pwk-122 #oscp/bok/metasploit-framework #oscp/payloads

## Contents

- [Summary](#summary)
- [Interpretation](#interpretation)
- [Exam workflow](#exam-workflow)
- [Commands](#commands)
- [References](#references)

## Summary

- A single payload is delivered as one complete payload; a staged payload starts with a small stage that establishes a channel and then receives the larger second stage.
- Staging affects exploit size, network flow, and callback requirements. A staged reverse payload needs the target to reach the handler and complete second-stage transfer.
- In Metasploit names, a slash form such as `windows/shell/reverse_tcp` is staged; an underscore form such as `windows/shell_reverse_tcp` is generally a single payload. Confirm the installed payload with `show payloads`/`info`.
- This clip teaches the distinction and runs no payload. Payload execution remains subject to the current exam's Metasploit target/use limits.

## Interpretation

- A callback alone does not prove a staged session completed; the handler must receive and launch the second stage.
- Payload choice depends on target OS/architecture, exploit constraints, permitted functionality, and reachable callback path—not on which option sounds most powerful.

## Exam workflow

1. Read the selected exploit's `info` and `show options`; determine supported payload platforms and required callback settings.
2. Compare staged vs single payload behavior and verify the target can reach the chosen handler address/port.
3. Select only a compatible payload allowed by current exam rules. A payload choice does not itself prove the exploit is valid.
4. In an authorized lab, verify handler connection and completed session separately; record the session host and user.

## Commands
**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

No payload is executed in this concept clip. In an authorized lab module, inspect available payloads and compare staged vs single names before choosing one:

```text
show payloads
set PAYLOAD windows/shell/reverse_tcp
show options
```

The payload shown is a staged reverse shell example from the course context, not a recommendation for an exam target. Inspect the module's supported payloads and use only what current rules permit.


## References

- [Current OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)

[← Metasploit: Match an Exploit and Configure a Payload](121%20-%20Metasploit%20Framework%20%E2%80%94%20Match%20an%20Exploit%20and%20Configure%20a%20Payload.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Metasploit: Meterpreter Session Enumeration →](123%20-%20Metasploit%20Framework%20%E2%80%94%20Meterpreter%20Session%20Enumeration.md)
