---
title: "Netcat — OSCP Study Summary"
clip: pwk-012
tags:
  - oscp/pwk-video
  - oscp/netcat
---
# Netcat — OSCP Study Summary

[← Kali Fundamentals](011%20-%20Kali%20Fundamentals%20%E2%80%94%20Essential%20Tools.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Banner Grabbing →](013%20-%20Banner%20Grabbing%20%E2%80%94%20OSCP%20Study%20Summary.md)

**Search tags:** #oscp/clip/pwk-012 #oscp/netcat

## Contents

- [Summary](#summary)
- [Interpretation](#interpretation)
- [Exam workflow](#exam-workflow)
- [Commands](#commands)
- [References](#references)

## Summary

- Netcat reads and writes TCP/UDP data as either a client or listener; client mode can test a known service, read a banner, and allow manual protocol interaction. Use it after port discovery during service enumeration.
- Use client mode to connect to an already identified endpoint; use listener mode only when a controlled lab system needs to accept an incoming connection.
- A successful TCP connection proves reachability at that time, not service identity or vulnerability. Read the greeting and continue with protocol-specific enumeration.

## Interpretation

- `nc` can open a TCP/UDP client connection or listen for a connection. Its role depends on the flags and which system runs it.
- A raw TCP connection carries bytes; it does not automatically encrypt or authenticate them. Do not send credentials or sensitive files over an untrusted network.
- Check Netcat's local help because option support differs between OpenBSD, traditional, and Windows builds.

## Exam workflow

1. **Start from an identified, in-scope service.** To inspect a lab SMTP greeting, connect to the known target and port:

   ```bash
   nc -nv 192.0.2.10 25
   ```

`-n` skips name lookups and `-v` reports connection status. Replace the documentation IP with the authorized host. Read the greeting; a connection does not prove the service is vulnerable.

2. **Interact only with the expected protocol.** For SMTP, send a harmless `HELP` request only if the service accepts it; record the response and avoid guessed credentials or state-changing commands.
3. **If a controlled system must receive a connection,** start a listener there first, then connect from the other authorized lab system. The port is opened on the listener side.
4. **Record the endpoint, direction, response, and time.** Continue with the protocol-specific lesson when the greeting or response identifies the service.

## Commands
**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

The clip introduces Netcat but does not show a command. These supplemental commands prepare for the directly demonstrated interaction in [PWK 13](013%20-%20Banner%20Grabbing%20—%20OSCP%20Study%20Summary.md); check local Netcat help because implementations differ.

### Client: connect to an identified service

```bash
nc -nv 192.0.2.10 25
```

Replace the documentation address with an authorized host and the port with one found during enumeration. `-n` skips lookups; `-v` reports connection status.

### Listener: controlled lab only

```bash
nc -nlvp 4444
```

Run only on the controlled receiving system; this opens local TCP/4444 and waits. Confirm the option syntax with `nc -h` on that implementation.


## References

- [Current OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)

[← Kali Fundamentals](011%20-%20Kali%20Fundamentals%20%E2%80%94%20Essential%20Tools.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Banner Grabbing →](013%20-%20Banner%20Grabbing%20%E2%80%94%20OSCP%20Study%20Summary.md)
