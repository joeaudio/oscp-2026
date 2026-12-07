---
title: "Port Redirection and Tunnelling — Proxychains"
clip: pwk-114
tags:
  - oscp/pwk-video
  - oscp/proxy-chains
---
# Port Redirection and Tunnelling — Proxychains

[← Port Redirection and Tunnelling: SSH Dynamic Proxies](113%20-%20Port%20Redirection%20and%20Tunnelling%20%E2%80%94%20SSH%20Dynamic%20Proxies.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Metasploit: Console and Core Components →](115%20-%20Metasploit%20Framework%20%E2%80%94%20Console%20and%20Core%20Components.md)

**Search tags:** #oscp/clip/pwk-114 #oscp/bok/port-redirection-and-ssh-tunneling #oscp/proxy-chains

## Contents

- [Summary](#summary)
- [Interpretation](#interpretation)
- [Exam workflow](#exam-workflow)
- [Commands](#commands)
- [References](#references)

## Summary

- Configure Proxychains to use the SOCKS4 listener at `127.0.0.1:8080` before launching a client through it; the wrapper affects only the command prefixed with `proxychains`.
- The lesson checks TCP/3389 across `192.0.2.15–22` with Nmap `-sT -Pn`, finds `.20` open, then connects `rdesktop` to that host through the proxy.
- TCP connect scanning is slower through a proxy and reports only the tested port state. A successful RDP connection validates the application path; a scan result alone does not.
- Treat the course subnet and RDP host as lab-only. Confirm scope and current exam tool rules before proxying scans or clients.

## Interpretation

- Proxychains typically requires TCP connect scans (`-sT`); raw-packet SYN scans (`-sS`) do not traverse ordinary SOCKS wrappers as expected.
- `-Pn` avoids host-discovery probes that may be unsupported through the proxy; narrow `-p` to the service of interest and limit the range to authorized hosts.
- Proxychains can silently change latency and failure behavior. Treat timeouts as inconclusive until the proxy and destination route are checked.

## Exam workflow

1. Establish the SOCKS listener first (PWK-113), then confirm Proxychains is configured for the same SOCKS version, address, and port.
2. In the course lab, test only the five-host range and RDP port shown: `proxychains nmap -p 3389 -sT -Pn 192.0.2.15-22 --open`.
3. The lesson reports `198.51.100.20:3389` open. Validate the service by connecting through the same proxy, not by connecting directly.
4. Keep the tunnel active while running `proxychains rdesktop 192.0.2.16`; a login prompt confirms an RDP service path, not successful authentication.
5. If the scan times out, check proxy configuration and tunnel routing before concluding the host or port is down. In an exam, use only tools explicitly allowed by the current rules.

## Commands
**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

The following reproduces the lesson's **isolated lab** check. Its private range is not a target to reuse; replace it only with a small, explicitly authorized range. Proxychains/Nmap combination is not an exam-permission claim.

```bash
proxychains nmap -p 3389 -sT -Pn 192.0.2.15-22 --open
proxychains rdesktop 192.0.2.16
```

The first command checks only TCP/3389 using a connect scan and skips host discovery. The second tests RDP through the proxy; it may prompt for credentials. Do not use an RDP client to test a different host than the one reported open.


## References

- [Current OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)

[← Port Redirection and Tunnelling: SSH Dynamic Proxies](113%20-%20Port%20Redirection%20and%20Tunnelling%20%E2%80%94%20SSH%20Dynamic%20Proxies.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Metasploit: Console and Core Components →](115%20-%20Metasploit%20Framework%20%E2%80%94%20Console%20and%20Core%20Components.md)
