---
title: "Port Redirection and Tunnelling — SSH Dynamic Proxies"
clip: pwk-113
tags:
  - oscp/pwk-video
  - oscp/dynamic-proxies
---
# Port Redirection and Tunnelling — SSH Dynamic Proxies

[← Port Redirection and Tunnelling: SSH Remote Forwarding](112%20-%20Port%20Redirection%20and%20Tunnelling%20%E2%80%94%20SSH%20Remote%20Forwarding.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Port Redirection and Tunnelling: Proxychains →](114%20-%20Port%20Redirection%20and%20Tunnelling%20%E2%80%94%20Proxychains.md)

**Search tags:** #oscp/clip/pwk-113 #oscp/bok/port-redirection-and-ssh-tunneling #oscp/dynamic-proxies

## Contents

- [Summary](#summary)
- [Interpretation](#interpretation)
- [Exam workflow](#exam-workflow)
- [Commands](#commands)
- [References](#references)

## Summary

- SSH dynamic forwarding creates a local SOCKS listener; each SOCKS-aware client request travels through the SSH host, which must be able to route to the destination.
- In this topology, the compromised DMZ host is the SSH server and Kali listens locally on TCP/8080. The proxy lets Kali reach authorized DMZ addresses that are not directly routable.
- A listening socket proves only that the local proxy opened. Confirm a proxied request reaches the intended in-scope service; keep the proxy bound to loopback to avoid exposing it.
- The clip's `ssh -D 8080` omits account, host, and password. Use the complete command below with authorized lab values; do not assume dynamic forwarding is permitted by exam rules.

## Interpretation

- `-D` is local dynamic forwarding, unlike `-L` (one fixed destination) and `-R` (listener on the SSH server). `127.0.0.1` restricts the SOCKS endpoint to the Kali machine.
- The SSH server supplies the route to the internal network; the Kali client tool must speak SOCKS or be wrapped by a compatible proxy tool.
- Prefer a specific destination and port check through the proxy over a broad scan: proxying adds latency and may not support every protocol or scan type.

## Exam workflow

1. Confirm the compromised SSH host and destination range are authorized; record the internal subnet and the service/port you need to reach.
2. From Kali, open a loopback-only SOCKS listener through the SSH host: `ssh -N -D 127.0.0.1:8080 root@192.0.2.10`.
3. Confirm Kali is listening with `ss -lnt | grep ':8080'`; this does not prove the remote route works.
4. Configure a SOCKS-capable client for SOCKS4/5 at `127.0.0.1:8080`, then test one known in-scope host and service. Use the proxychains scan in PWK-114 only when its limitations and exam rules permit it.
5. If the request fails, check SSH authentication, the proxy type/port, the SSH host's route, and the destination service independently.

## Commands
**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

```bash
ssh -N -D 127.0.0.1:8080 root@192.0.2.10
ss -lnt | grep ':8080'
```

`192.0.2.10` is a documentation address; replace it with the authorized SSH host and account. The video uses root login, but use the least-privileged authorized account. The course's short `ssh -D 8080` is incomplete without the SSH destination. The `ss` check verifies only the local listener.


## References

- [Current OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)

[← Port Redirection and Tunnelling: SSH Remote Forwarding](112%20-%20Port%20Redirection%20and%20Tunnelling%20%E2%80%94%20SSH%20Remote%20Forwarding.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Port Redirection and Tunnelling: Proxychains →](114%20-%20Port%20Redirection%20and%20Tunnelling%20%E2%80%94%20Proxychains.md)
