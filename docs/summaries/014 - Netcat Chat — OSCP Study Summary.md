---
title: "Netcat Chat — OSCP Study Summary"
clip: pwk-014
tags:
  - oscp/pwk-video
  - oscp/netcat-chat
---
# Netcat Chat — OSCP Study Summary

[← Banner Grabbing](013%20-%20Banner%20Grabbing%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Netcat Command Execution →](015%20-%20Netcat%20Command%20Execution%20%E2%80%94%20OSCP%20Study%20Summary.md)

**Search tags:** #oscp/clip/pwk-014 #oscp/netcat-chat

## Contents

- [Summary](#summary)
- [Interpretation](#interpretation)
- [Exam workflow](#exam-workflow)
- [Commands](#commands)
- [References](#references)

## Summary

- In the clip, the Windows 7 lab host listens on TCP/4444 and Kali connects as the client; the same connection carries chat text or file bytes. The receiving process redirects standard output to a file, while the sender redirects the source file to standard input.
- A listener opens the port; the client connects to it. The clip's Windows host listens on TCP/4444 while Kali sends.
- Redirect received bytes to a new file, then verify transfer integrity with matching hashes; a successful connection alone is insufficient.
- Netcat transfers are raw and unauthenticated. Use a controlled lab network and follow the current Exam Guide for assessment tool use.

## Interpretation

- The Windows lab machine listens on TCP/4444; Kali initiates the connection. The listener, not the client, owns the waiting socket.
- Netcat carries raw bytes. For file transfer, the receiver redirects standard output to a file and the sender redirects the source file to standard input.
- Netcat reports a connection, not reliable transfer completion. Compare SHA-256 hashes at both ends before using the received file.
- This is an isolated lab transfer example. Do not use an untrusted network path or transfer executable files without an explicit authorized need.

## Exam workflow

1. **On the receiving Windows lab host, place the Netcat executable in the command search path as shown, then listen on TCP/4444.** In the video it is copied to `C:\Windows` so `nc.exe` can be invoked from Command Prompt. For the transfer, redirect received bytes to a destination file:

   ```bash
   nc.exe -nlvp 4444 > incoming.exe
   ```

The Windows listener uses the course `nc.exe` build; confirm flags with `nc.exe -h` because variants differ. `>` creates or truncates `incoming.exe`. Keep this transfer inside an isolated lab.

2. **On Kali, connect to the receiving host and send a file:**

   ```bash
   nc -nv 192.0.2.20 4444 < /usr/share/windows-binaries/wget.exe
   ```

Replace the documentation IP with the controlled Windows receiver. This follows the clip's Kali source path and redirection pattern. `<` feeds file bytes to Netcat; a connection message alone does not prove all bytes arrived.

3. **Wait for both Netcat processes to close, then compare hashes.** On Kali run `sha256sum ./sample.bin`; on a Windows receiver use `certutil -hashfile incoming.bin SHA256`. Matching digests verify byte-for-byte transfer.

4. **Record both endpoints and the result.** Do not treat a successful chat or transfer as proof of a target vulnerability. Check current assessment rules before using a transfer method.

## Commands
**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

Run only between controlled systems on an authorized lab network. The clip's Windows Netcat variant may use different flags; check `nc -h` on both systems before starting.

### Listener: receiver

```bash
nc -nlvp 4444
```

For a file receive, redirect output to a new destination:

```bash
nc -nlvp 4444 > incoming.bin
```

`>` creates or truncates the destination file.

### Client: Kali sender

```bash
nc -nv 192.0.2.20 4444 < ./sample.bin
```

Replace the documentation IP with the controlled listener and `sample.bin` with the file being transferred. `<` feeds the file to Netcat as standard input. Netcat provides no reliable completion status.

### Verify the received file

```bash
sha256sum ./sample.bin
```

On a Windows receiver, calculate the received-file hash with:

```bash
certutil -hashfile incoming.bin SHA256
```

Matching SHA-256 values confirm identical contents. This verification is a recommended addition; the clip instead tests whether the received `wget.exe` runs. Do not execute an untrusted binary outside an isolated lab.


## References

- [OSCP+ Reporting Requirements](https://help.offsec.com/hc/en-us/articles/360046787731-OSCP-Reporting-Requirements)
- [Netcat manual](https://manpages.debian.org/bookworm/netcat-openbsd/nc.openbsd.1.en.html)
- [Current OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)

[← Banner Grabbing](013%20-%20Banner%20Grabbing%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Netcat Command Execution →](015%20-%20Netcat%20Command%20Execution%20%E2%80%94%20OSCP%20Study%20Summary.md)
