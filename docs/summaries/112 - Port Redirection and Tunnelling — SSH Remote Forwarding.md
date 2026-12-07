---
title: "Port Redirection and Tunnelling — SSH Remote Forwarding"
clip: pwk-112
tags:
  - oscp/pwk-video
  - oscp/ssh-tunnels
---
# Port Redirection and Tunnelling — SSH Remote Forwarding

[← Port Redirection and Tunnelling: Rinetd Port Forwarding](111%20-%20Port%20Redirection%20and%20Tunnelling%20%E2%80%94%20Rinetd%20Port%20Forwarding.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Port Redirection and Tunnelling: SSH Dynamic Proxies →](113%20-%20Port%20Redirection%20and%20Tunnelling%20%E2%80%94%20SSH%20Dynamic%20Proxies.md)

**Search tags:** #oscp/clip/pwk-112 #oscp/bok/port-redirection-and-ssh-tunneling #oscp/ssh-tunnels

## Contents

- [Summary](#summary)
- [Interpretation](#interpretation)
- [Exam workflow](#exam-workflow)
- [Commands](#commands)
- [References](#references)

## Summary

- `-L` creates a local listener that forwards through SSH to a service reachable from the SSH server. `-R` creates a listener on the SSH server and forwards back to a service reachable from the SSH client.
- PWK 112 uses remote forwarding: an internal Windows host initiates SSH to the reachable SSH server, exposing its local RDP TCP/3389 at TCP/3390 on the SSH side.
- Verify the SSH connection and remote listener, then connect an RDP client to the SSH server’s port 3390. A listener alone does not prove the backend RDP service works.
- The course’s Plink target and credentials are lab-specific; the command below uses OpenSSH syntax and documentation values for the same topology.

## Interpretation

- In `-R 3390:127.0.0.1:3389`, port 3390 is opened on the SSH server; `127.0.0.1:3389` is resolved from the SSH client/internal host.
- Run the SSH client from the internal host that can reach the local RDP service. Do not run it from Kali if the goal is to expose a different internal host’s loopback service.
- `ss -lnt` on the SSH server verifies the listener; an RDP client check verifies the forwarded application path.

## Exam workflow

1. Confirm the internal host, SSH server, and RDP service are in scope; verify RDP listens on the internal host’s loopback/interface.
2. From that internal host, establish SSH to the reachable server and request remote forward `3390 → client-side 127.0.0.1:3389`.
3. On the SSH server, check for a listener on TCP/3390 with `ss -lnt`.
4. From the SSH server, connect an RDP client to `127.0.0.1:3390`; confirm the RDP handshake/login separately.
5. If no listener appears, check SSH forwarding policy, port conflicts, and tunnel session state. If it listens but RDP fails, test the internal RDP service.

## Commands
**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

```bash
# Run on the internal host; key authentication/host key must already be trusted.
ssh -N -R 3390:127.0.0.1:3389 kali@192.0.2.10

# On the SSH server, verify its remote-forward listener.
ss -lnt | grep ':3390'

# From the SSH server, test the forwarded RDP service.
xfreerdp /v:127.0.0.1:3390
```

`192.0.2.10` is a documentation IP; replace with the authorized SSH server. The SSH command must run on the internal host whose local RDP service is being forwarded. The example assumes key authentication and an accepted host key; it contains no password. Keep the tunnel session open while testing.


## References

- [Current OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)

[← Port Redirection and Tunnelling: Rinetd Port Forwarding](111%20-%20Port%20Redirection%20and%20Tunnelling%20%E2%80%94%20Rinetd%20Port%20Forwarding.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Port Redirection and Tunnelling: SSH Dynamic Proxies →](113%20-%20Port%20Redirection%20and%20Tunnelling%20%E2%80%94%20SSH%20Dynamic%20Proxies.md)
