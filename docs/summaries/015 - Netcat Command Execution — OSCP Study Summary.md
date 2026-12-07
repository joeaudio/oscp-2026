---
title: "Netcat Command Execution — OSCP Study Summary"
clip: pwk-015
tags:
  - oscp/netcat
  - oscp/shells
  - oscp/post-exploitation
  - oscp/lab-only
---
# Netcat Command Execution — OSCP Study Summary

[← Netcat Chat](014%20-%20Netcat%20Chat%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Bind Shell →](016%20-%20Bind%20Shell%20%E2%80%94%20OSCP%20Study%20Summary.md)

**Search tags:** #oscp/clip/pwk-015 #oscp/netcat #oscp/shells #oscp/post-exploitation #oscp/lab-only

## Contents

- [Summary](#summary)
- [Interpretation](#interpretation)
- [Exam workflow](#exam-workflow)
- [Commands](#commands)
- [References](#references)

## Summary

- Netcat shell execution redirects a command interpreter's stdin, stdout, and stderr through a TCP/UDP socket so a remote client can issue commands and receive output.
- In a **bind shell**, the target listens and the operator connects. In a **reverse shell**, the target connects back to the operator’s listener.
- Shell access is a foothold, not proof of privilege or full compromise. Verify the user and host, then follow the applicable enumeration and privilege-escalation steps.
- The current exam guide does not name Netcat shell execution as an allowed example, so do not assume it is permitted. Use the guide and target instructions to choose the exam attack path.

## Interpretation

- **Standard input (stdin)** carries commands into the shell; **standard output/error (stdout/stderr)** carry command results and errors back to the client.
- A listener that exposes a shell grants command execution to whoever can reach it. Restrict testing to an isolated, authorized lab.
- A successful connection proves only that the socket and attached process communicate; use `whoami` and `hostname` to verify the session context.
- Netcat implementations differ. Options such as `-e` may be absent or behave differently; identify the installed variant before relying on a command.

## Exam workflow

1. **Gain access using a method allowed by the current exam guide and target objective.** Do not use the Netcat shell-execution technique from this lesson as an exam command.
2. **Verify the interactive session.** Run `whoami` and `hostname`; on Windows, use `whoami /all` to inspect group membership. Record the account, host, and privilege level.
3. **Continue with local enumeration.** Use the OS-specific privilege-escalation workflow and treat the session as low privilege until output proves otherwise.
4. **For proof, follow the exam guide.** Obtain proof through an interactive shell using `cat` or `type` from the original proof-file location, and capture the required screenshot.

## Commands
**Detailed lesson:** PWK 15 — Executing Commands. **Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

These are post-access verification commands for an interactive shell obtained through an exam-permitted attack path. They do not create a shell.

**Linux**

```bash
whoami
hostname
id
```

`whoami` identifies the current account; `hostname` identifies the system; `id` shows UID and group memberships. Use the output to choose the correct local enumeration path.

**Windows**

```cmd
whoami
whoami /all
hostname
```

`whoami /all` displays the current identity, groups, and privileges. Record the results before assessing local escalation paths.

**Proof-file verification**

```bash
cat /root/proof.txt
```

```cmd
 type C:\Users\Administrator\Desktop\proof.txt
```

Use the actual proof-file path and the required interactive shell. The Exam Guide requires the proof contents to be retrieved with `cat` or `type` from the original location and shown with the target IP in a screenshot. Do not use a web shell for proof retrieval.

## References

- PWK 16 — Bind Shell
- PWK 17 — Reverse Shell
- [OSCP+ Exam Guide — restrictions and proof requirements](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)

[← Netcat Chat](014%20-%20Netcat%20Chat%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Bind Shell →](016%20-%20Bind%20Shell%20%E2%80%94%20OSCP%20Study%20Summary.md)
