---
title: "Metasploit Framework — Meterpreter File Transfer and Shell"
clip: pwk-124
tags:
  - oscp/pwk-video
  - oscp/meterpreter-in-action
---
# Metasploit Framework — Meterpreter File Transfer and Shell

[← Metasploit: Meterpreter Session Enumeration](123%20-%20Metasploit%20Framework%20%E2%80%94%20Meterpreter%20Session%20Enumeration.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Metasploit: Payload Transports and Callback Behavior →](125%20-%20Metasploit%20Framework%20%E2%80%94%20Payload%20Transports%20and%20Callback%20Behavior.md)

**Search tags:** #oscp/clip/pwk-124 #oscp/bok/metasploit-framework #oscp/meterpreter-in-action

## Contents

- [Summary](#summary)
- [Interpretation](#interpretation)
- [Exam workflow](#exam-workflow)
- [Commands](#commands)
- [References](#references)

## Summary

- Meterpreter's `upload` copies a local file to the target; `download` copies a target file to Kali. Verify both paths and completion output before relying on a transfer.
- The lab uploads `/usr/share/windows-binaries/nc.exe` to `C:\\Users\\Offsec\\nc.exe`, downloads `C:\\Windows\\system32\\calc.exe` to `/tmp/calc.exe`, then uses `shell` to open a Windows command prompt.
- Use `shell` only when a native command is needed. If that child shell exits while Meterpreter remains, spawn another with `shell`; exiting Meterpreter closes the access channel.
- These file transfers are isolated lab demonstrations. Do not upload tools or collect files unless specifically authorized and necessary.

## Interpretation

- A transfer confirmation proves bytes were copied to the reported path, not that the file is trustworthy or usable. Verify expected size/hash where integrity matters.
- The uploaded Netcat binary is a course lab tool, not a default exam step. Use native capabilities or an explicitly permitted transfer only when required.
- Keep local and remote path syntax distinct: Windows paths use backslashes; the Kali destination is `/tmp/calc.exe`.

## Exam workflow

1. Confirm the correct authorized Meterpreter session and account before any file operation.
2. For a lab upload, identify the exact local file and writable target path; verify the transfer completion and destination.
3. For a download, specify the exact authorized remote file and local evidence path; confirm completion and preserve the file securely.
4. Use `shell` for a native command prompt only when needed; run `exit` to return to Meterpreter, then verify the session remains active.
5. Close the session when finished. Follow the current exam guide for Meterpreter use and avoid transferring unrelated binaries/data.

## Commands
**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

**Isolated lab examples only:** these reproduce the lesson's utility upload and calculator download. Use them only against the controlled Windows lab host.

```text
upload /usr/share/windows-binaries/nc.exe C:\\Users\\Offsec\\nc.exe
download C:\\Windows\\system32\\calc.exe /tmp/calc.exe
shell
```

Check the session target and authorization before copying. Verify the `uploaded`/`downloaded` completion lines and resulting file paths. `shell` opens a Windows command prompt; `exit` returns to Meterpreter while its session remains open. Current guide restrictions apply.


## References

- [Current OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)

[← Metasploit: Meterpreter Session Enumeration](123%20-%20Metasploit%20Framework%20%E2%80%94%20Meterpreter%20Session%20Enumeration.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Metasploit: Payload Transports and Callback Behavior →](125%20-%20Metasploit%20Framework%20%E2%80%94%20Payload%20Transports%20and%20Callback%20Behavior.md)
