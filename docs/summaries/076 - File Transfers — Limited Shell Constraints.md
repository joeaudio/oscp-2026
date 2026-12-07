---
title: "File Transfers — Limited Shell Constraints"
clip: pwk-076
tags:
  - oscp/pwk-video
  - oscp/file-transfer
---
# File Transfers — Limited Shell Constraints

[← Cross-Compiling](075%20-%20Cross-Compiling%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [TFTP Transfers →](077%20-%20TFTP%20Transfers%20%E2%80%94%20OSCP%20Study%20Summary.md)

**Search tags:** #oscp/clip/pwk-076 #oscp/bok/information-gathering/active #oscp/file-transfer

## Contents

- [Summary](#summary)
- [Interpretation](#interpretation)
- [Exam workflow](#exam-workflow)
- [Commands](#commands)
- [References](#references)

## Summary

- A basic redirected shell often cannot handle interactive transfer clients: the lesson’s Windows `ftp` session waits at a username prompt and may hang or drop the shell.
- Check which transfer tools are already available on the target, then choose a non-interactive method appropriate to its OS and the shell you have.
- After a transfer, verify the destination file and its integrity before using it. Keep transfer commands short so failures do not consume the shell session.
- File transfer supports post-exploitation tasks but is not a standalone named objective in the current OSCP Body of Knowledge.

## Interpretation

- The key constraint is the shell’s input/output handling. A command that expects prompts can stall even when the target is still reachable.
- `curl` and `wget` may be available on Unix-like targets, but availability and options vary; check first and use a non-interactive invocation.
- The FTP example demonstrates a failure mode, not a recommended transfer method from a basic redirected shell. Prefer a supported non-interactive method and verify the result.

## Exam workflow

1. Identify the target OS, current shell type, and the file’s authorized source and destination.
2. Check for available transfer tools without starting an interactive client: on Unix-like shells use `command -v curl wget`; in Windows Command Prompt use `where curl`.
3. Choose a non-interactive transfer method supported by the target and reachable from the lab network. Avoid entering `ftp` at an interactive username/password prompt through a basic redirected shell.
4. Confirm the command completed, list the destination file, and compare a checksum when one is available before executing or relying on it.

## Commands
**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

These are supplemental availability checks; the clip demonstrates why interactive FTP can stall but does not show a completed transfer command.

```bash
# Unix-like target: report which non-interactive download tools are installed.
command -v curl wget

# Windows Command Prompt: check whether curl is available.
where curl
```

Do not run `ftp` interactively through a basic redirected shell. Choose a transfer command only after confirming the target tool, network path, and destination; see the linked file-transfer lesson for methods by platform.


## References

- [Current OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)

[← Cross-Compiling](075%20-%20Cross-Compiling%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [TFTP Transfers →](077%20-%20TFTP%20Transfers%20%E2%80%94%20OSCP%20Study%20Summary.md)
