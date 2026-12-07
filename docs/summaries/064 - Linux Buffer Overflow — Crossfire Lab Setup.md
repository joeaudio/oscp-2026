---
title: "Linux Buffer Overflow — Crossfire Lab Setup"
clip: pwk-064
tags:
  - oscp/pwk-video
  - oscp/linux-buffer-overflow
---
# Linux Buffer Overflow — Crossfire Lab Setup

[← Shellcode Payload](063%20-%20Shellcode%20Payload%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Controlling EIP (065) →](065%20-%20Controlling%20EIP%20%E2%80%94%20OSCP%20Study%20Summary.md)

**Search tags:** #oscp/clip/pwk-064 #oscp/bok/fixing-exploits #oscp/linux-buffer-overflow

## Contents

- [Summary](#summary)
- [Interpretation](#interpretation)
- [Exam workflow](#exam-workflow)
- [Commands](#commands)
- [References](#references)

## Summary

- The clip checks the 32-bit non-PAE lab kernel with `uname -a`, restricts Crossfire TCP/13327 and bind-shell TCP/4444 to loopback, starts Crossfire in EDB, then sends the 4,379-`A` crash PoC to `127.0.0.1:13327`.
- The local PoC sends `setup sound` + 4,379 `A`s + terminator bytes to `127.0.0.1:13327`; EIP becomes `0x41414141`, showing the input reached EIP in this build.
- A crash/register overwrite is not a measured offset or working exploit. The 32-bit kernel, binary, payload size, and ports are historical lab assumptions and must not be reused for another target.
- Run this only on the isolated local course VM; verify the firewall rules before launching the vulnerable service.

## Interpretation

- The video’s Crossfire exercise depends on an old 32-bit non-PAE Kali setup; `uname -a` is a compatibility check for that lab, not a general exam prerequisite.
- Crossfire listens on TCP/13327 and the later bind shell uses TCP/4444. Restrict both to loopback before starting either vulnerable service or listener.
- The PoC prefixes the 4,379 `A`s with the Crossfire `setup sound` command and appends protocol terminators. The observed `0x41414141` EIP proves overwrite for this run, not precise offset or code execution.
- Preserve the PoC and debugger evidence; later lessons determine offset and control flow. Do not expose the vulnerable service or bind shell to the network.

## Exam workflow

1. Use the historical isolated Crossfire lab VM and check its architecture with `uname -a`; the video expects 32-bit non-PAE Kali.
2. Before starting Crossfire, insert loopback-only inbound restrictions for TCP/13327 and TCP/4444, then inspect the active INPUT rules.
3. Start Crossfire under EDB, resume it, and run the supplied local PoC against `127.0.0.1:13327`.
4. In EDB, inspect the exception and EIP. `0x41414141` means the `A` bytes overwrite EIP in this run; note that the exact offset is not established here.
5. Stop/restart Crossfire and remove the lab firewall rules when finished, restoring the VM to its prior state. Do not make the vulnerable service externally reachable.

## Commands
**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

Use these source-backed examples at the matching workflow stage. Replace lab-specific values with authorized inputs; check tool restrictions before exam use.

### Check architecture and isolate the two lab ports

```bash
uname -a
sudo iptables -I INPUT 1 -p tcp --dport 13327 ! -i lo -j DROP
sudo iptables -I INPUT 1 -p tcp --dport 4444 ! -i lo -j DROP
sudo iptables -S INPUT
```

### Start the vulnerable service and run the local test

```bash
edb --run /usr/games/crossfire/bin/crossfire
python2 "/home/kali/Documents/Obsidian Vault/OSCP Notes/PEN-200/08 - Linux BO Example/64 - Overview/scripts/pwk-064-crossfire-crash.py"
```

### Remove the two lab-only firewall rules after stopping Crossfire

```bash
sudo iptables -D INPUT -p tcp --dport 13327 ! -i lo -j DROP
sudo iptables -D INPUT -p tcp --dport 4444 ! -i lo -j DROP
```

The firewall rules block non-loopback input to the two vulnerable lab ports; inspect the active rules and confirm Crossfire is local before testing. The Python 2 PoC targets `127.0.0.1:13327` and intentionally crashes the isolated service. These paths/commands are historical lab material, not exam instructions; delete only the matching rules you added.


## References

- [OffSec BOK](https://help.offsec.com/hc/en-us/articles/38543335188756-OSCP-Body-of-knowledge)
- [Current OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)

[← Shellcode Payload](063%20-%20Shellcode%20Payload%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Controlling EIP (065) →](065%20-%20Controlling%20EIP%20%E2%80%94%20OSCP%20Study%20Summary.md)
