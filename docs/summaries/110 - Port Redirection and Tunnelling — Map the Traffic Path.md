---
title: "Port Redirection and Tunnelling — Map the Traffic Path"
clip: pwk-110
tags:
  - oscp/pwk-video
  - oscp/port-redirection
---
# Port Redirection and Tunnelling — Map the Traffic Path

[← LM and NTLM](109%20-%20LM%20and%20NTLM%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Port Redirection and Tunnelling: Rinetd Port Forwarding →](111%20-%20Port%20Redirection%20and%20Tunnelling%20%E2%80%94%20Rinetd%20Port%20Forwarding.md)

**Search tags:** #oscp/clip/pwk-110 #oscp/bok/port-redirection-and-ssh-tunneling #oscp/port-redirection

## Contents

- [Summary](#summary)
- [Interpretation](#interpretation)
- [Exam workflow](#exam-workflow)
- [Commands](#commands)
- [References](#references)

## Summary

- Port forwarding changes the route between a client and a service; tunnelling carries traffic through an intermediary, often across a network boundary.
- Before choosing a technique, map the client, reachable intermediary, destination host/service, source and destination ports, and which direction traffic can flow.
- Verify every hop separately: a reachable tunnel endpoint does not prove the destination service is listening or usable.
- This clip is the module introduction and shows no command or test result. Continue to [[pwk-111-summary|Rinetd forwarding]] and [[pwk-112-summary|SSH remote forwarding]] for concrete topologies.

## Interpretation

- Decide which system can initiate the connection and which service is inaccessible; that determines whether a forward or reverse tunnel fits.
- Record bind interface/port and destination address/port before configuring a relay.
- Test client-to-intermediary, intermediary-to-service, and the application protocol separately. A tunnel can be up while the backend remains unavailable.

## Exam workflow

1. Confirm all hosts and services are in scope; sketch the source client, reachable pivot, and destination service.
2. Record allowed outbound/inbound paths and exact interfaces/ports; identify which hop is blocked.
3. Choose a forwarding method that matches the direction of the connection: PWK 111 shows a proxy listener; PWK 112 shows SSH remote forwarding.
4. Verify the listener on the relay, then test the destination protocol through it.
5. If the service fails, test each network hop and backend service separately before changing the tunnel.

## Commands
**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

No command is shown in this introduction. Use it to map the traffic path before selecting a specific setup: continue to [PWK 111 — Port Forwarding](111%20-%20Port%20Redirection%20and%20Tunnelling%20—%20Rinetd%20Port%20Forwarding.md) or [PWK 112 — SSH Tunnels](112%20-%20Port%20Redirection%20and%20Tunnelling%20—%20SSH%20Remote%20Forwarding.md) for their step-by-step examples.


## References

- [Current OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)

[← LM and NTLM](109%20-%20LM%20and%20NTLM%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Port Redirection and Tunnelling: Rinetd Port Forwarding →](111%20-%20Port%20Redirection%20and%20Tunnelling%20%E2%80%94%20Rinetd%20Port%20Forwarding.md)
