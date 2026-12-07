---
title: "SSH Service — OSCP Study Summary"
clip: pwk-004
tags:
  - oscp/pwk-video
  - oscp/ssh-service
---
# SSH Service — OSCP Study Summary

[← Services in Kali](003%20-%20Services%20in%20Kali%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [HTTP Service →](005%20-%20HTTP%20Service%20%E2%80%94%20OSCP%20Study%20Summary.md)

**Search tags:** #oscp/clip/pwk-004 #oscp/ssh-service

## Contents

- [Summary](#summary)
- [Interpretation](#interpretation)
- [Exam workflow](#exam-workflow)
- [Commands](#commands)
- [References](#references)

## Summary

- Learn the local service-check loop: start SSH on the Kali VM, confirm its listening socket and owning process, then stop it and confirm the listener is gone. This builds attack-machine fluency; it is not a direct OSCP target objective.
- Start SSH only for the lab task, inspect the TCP/22 listener and owning process, then stop the service and confirm the listener closes (transcript, lesson).
- A wildcard bind such as `0.0.0.0:22` listens on all IPv4 interfaces; `:::22` is the IPv6 wildcard. This describes local exposure, not proof that another host can reach it.
- For an exam target, enumerate its SSH service as an exposed target service; do not confuse that task with starting SSH on Kali.

## Interpretation

- `netstat -antp | grep sshd` shows TCP listeners and the owning SSH daemon; after stopping the service, repeat the check and expect no matching listener.
- A local listener check does not establish remote firewall/routing reachability.
- For an exam target, enumerate its SSH service as an exposed target service; do not confuse that task with starting SSH on Kali.

## Exam workflow

1. Start SSH only if needed for the local lab task: `sudo service ssh start`.
2. Confirm the daemon owns a TCP/22 listening socket with `sudo netstat -antp | grep sshd`; identify IPv4/IPv6 wildcard binds.
3. Stop SSH with `sudo service ssh stop`, then repeat the listener check. No matching output confirms the local listener has closed.

## Commands
**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

```bash
sudo service ssh start
sudo netstat -antp | grep sshd
sudo service ssh stop
sudo netstat -antp | grep sshd
```

The transcript uses `service ssh start/stop` and filters `netstat` output for `sshd`. `-a` lists all sockets, `-n` keeps numeric endpoints, `-t` selects TCP, and `-p` displays the process. The second check should return no SSH listener. These are Kali VM administration commands, not target-side exam commands.


## References

- [Authoritative References List](https://help.offsec.com/hc/en-us/articles/37192004980628-Authoritative-References-List-OSCP#h_01JTG7JZSXQ3P7C7NERQWSJBDN)
- [Current OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)

[← Services in Kali](003%20-%20Services%20in%20Kali%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [HTTP Service →](005%20-%20HTTP%20Service%20%E2%80%94%20OSCP%20Study%20Summary.md)
