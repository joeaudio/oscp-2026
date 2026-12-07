---
title: "Metasploit Framework — Meterpreter Session Enumeration"
clip: pwk-123
tags:
  - oscp/pwk-video
  - oscp/meterpreter
---
# Metasploit Framework — Meterpreter Session Enumeration

[← Metasploit: Staged and Single Payloads](122%20-%20Metasploit%20Framework%20%E2%80%94%20Staged%20and%20Single%20Payloads.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Metasploit: Meterpreter File Transfer and Shell →](124%20-%20Metasploit%20Framework%20%E2%80%94%20Meterpreter%20File%20Transfer%20and%20Shell.md)

**Search tags:** #oscp/clip/pwk-123 #oscp/bok/metasploit-framework #oscp/meterpreter

## Contents

- [Summary](#summary)
- [Interpretation](#interpretation)
- [Exam workflow](#exam-workflow)
- [Commands](#commands)
- [References](#references)

## Summary

- Meterpreter is an interactive, extensible session; begin with `sysinfo` and `getuid` to identify the host, OS/architecture, and session account before further actions.
- The lab switches the Seattle Lab Mail exploit to a Windows reverse Meterpreter payload, then demonstrates `help`, `sysinfo`, `getuid`, and `search -f *pass*.txt` on one Windows 7 target.
- File search can reveal candidate files but does not establish their contents or relevance. Keep searches narrow and within the authorized target.
- Meterpreter/module execution is limited by the current exam guide; the course's legacy vulnerable mail-server example is isolated lab material.

## Interpretation

- `sysinfo` reports host platform details; `getuid` reports the session identity. Neither proves administrative privileges unless the returned identity supports that conclusion.
- `search -f` searches the remote file system by filename pattern; results are paths, not file contents. Avoid broad searches that collect unrelated sensitive data.
- Do not treat receipt of a Meterpreter prompt as proof of privilege escalation; verify effective identity and required access.

## Exam workflow

1. Confirm the permitted session belongs to the intended in-scope host; run `sysinfo` and `getuid` first.
2. Compare OS/architecture and account against the task objective; record the output that supports each conclusion.
3. If a specific filename is relevant, use a narrow `search -f` pattern and inspect only authorized results.
4. Confirm the current exam guide permits Meterpreter/module use on that target; use a manual shell where required.
5. Before reporting access or escalation, verify the effective account and the protected resource/action actually available.

## Commands
**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

**Lab-only Meterpreter session checks:**

```text
sysinfo
getuid
search -f *pass*.txt
```

The search reproduces the course's filename pattern; use only on an authorized lab session because filenames may expose sensitive material. The exploit/payload and session remain subject to current exam restrictions. These commands prove only the details they return.


## References

- [Current OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)

[← Metasploit: Staged and Single Payloads](122%20-%20Metasploit%20Framework%20%E2%80%94%20Staged%20and%20Single%20Payloads.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Metasploit: Meterpreter File Transfer and Shell →](124%20-%20Metasploit%20Framework%20%E2%80%94%20Meterpreter%20File%20Transfer%20and%20Shell.md)
