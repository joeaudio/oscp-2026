---
title: "Port Redirection and Tunnelling — Rinetd Port Forwarding"
clip: pwk-111
tags:
  - oscp/pwk-video
  - oscp/port-forwarding
---
# Port Redirection and Tunnelling — Rinetd Port Forwarding

[← Port Redirection and Tunnelling: Map the Traffic Path](110%20-%20Port%20Redirection%20and%20Tunnelling%20%E2%80%94%20Map%20the%20Traffic%20Path.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Port Redirection and Tunnelling: SSH Remote Forwarding →](112%20-%20Port%20Redirection%20and%20Tunnelling%20%E2%80%94%20SSH%20Remote%20Forwarding.md)

**Search tags:** #oscp/clip/pwk-111 #oscp/bok/port-redirection-and-ssh-tunneling #oscp/port-forwarding

## Contents

- [Summary](#summary)
- [Interpretation](#interpretation)
- [Exam workflow](#exam-workflow)
- [Commands](#commands)
- [References](#references)

## Summary

- In the lesson topology, an internal Windows client can reach the Linux proxy on TCP/80 but cannot reach the Windows 2003 RDP service on TCP/3389 directly.
- Rinetd binds to the proxy’s reachable interface/port and forwards each connection to the RDP host/port. The mapping order is `bind address`, `bind port`, `destination address`, `destination port`.
- Verify the proxy listener with `ss -lnt`, then connect an authorized RDP client to the proxy endpoint. A listening port alone does not prove the backend connection works.
- The lab addresses and RDP host are not reusable values; the transferable skill is mapping and testing the two network hops.

## Interpretation

- Rinetd is a TCP relay: client → proxy listener → destination service. The proxy must be reachable from the client and able to reach the backend.
- Bind only to the interface needed for the authorized path; avoid exposing a relay on unrelated interfaces.
- If the listener is present but RDP fails, check proxy-to-backend routing/firewall and the destination RDP service separately.

## Exam workflow

1. Confirm the client, proxy, and RDP destination are authorized; verify the client cannot reach destination TCP/3389 directly.
2. On the proxy, configure Rinetd with the reachable proxy interface and port, followed by the destination RDP address and port.
3. Start the relay using the installed service’s documented procedure; the course command is version-specific.
4. Run `ss -lnt` on the proxy and confirm the expected listener.
5. Connect the RDP client to the proxy address/port. If it fails, test proxy-to-destination reachability and RDP service state before changing the mapping.

## Commands
**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

Install/configure the relay on the authorized proxy. On Kali/Debian with systemd, install Rinetd and edit its configuration:

```bash
sudo apt update
sudo apt install rinetd
sudoedit /etc/rinetd.conf
```

Add this line to `/etc/rinetd.conf` (documentation addresses; replace with authorized lab endpoints):

```text
192.0.2.10 80 192.0.2.20 3389
```

The fields are proxy bind address, listening TCP port, RDP destination, and destination port. Check the listener on the proxy:

```bash
sudo systemctl enable --now rinetd
sudo systemctl status rinetd --no-pager
ss -lnt
```

Then test the RDP application through the proxy:

```bash
xfreerdp /v:192.0.2.10:80
```

The documentation addresses are examples; substitute scoped lab values. `systemctl` commands apply to systemd-based Kali; if the installed package uses a different service name or init system, check `systemctl list-unit-files '*rinetd*'` and the package documentation. `ss` proves only that a local socket is listening. A successful RDP handshake is needed to verify the full relay path. Stop the relay when the lab is complete with `sudo systemctl stop rinetd`.


## References

- [Current OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)

[← Port Redirection and Tunnelling: Map the Traffic Path](110%20-%20Port%20Redirection%20and%20Tunnelling%20%E2%80%94%20Map%20the%20Traffic%20Path.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Port Redirection and Tunnelling: SSH Remote Forwarding →](112%20-%20Port%20Redirection%20and%20Tunnelling%20%E2%80%94%20SSH%20Remote%20Forwarding.md)
