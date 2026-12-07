---
title: "Services in Kali — OSCP Study Summary"
clip: pwk-003
tags:
  - oscp/pwk-video
  - oscp/services-in-kali
---
# Services in Kali — OSCP Study Summary

[← Finding Files](002%20-%20Finding%20Files%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [SSH Service →](004%20-%20SSH%20Service%20%E2%80%94%20OSCP%20Study%20Summary.md)

**Search tags:** #oscp/clip/pwk-003 #oscp/services-in-kali

## Contents

- [Summary](#summary)
- [Interpretation](#interpretation)
- [Exam workflow](#exam-workflow)
- [Commands](#commands)
- [References](#references)

## Summary

- Learn to reduce unnecessary exposure on the Kali attack VM: secure the local account, start a service only when needed, and verify its state. This supports safe, reliable lab work; it is not itself a scored OSCP target task.
- Change any known default or weak Kali VM credential before starting network services. Use `passwd`; never reuse or publish the new credential.
- Start only a service needed for the lab, verify its listener, and stop it when finished. Kali's service defaults can vary by release and image, so check the actual state.
- This is Kali VM hygiene, not a direct OSCP target objective. Kali's default service policy can vary by release; check the installed image rather than assuming a service is disabled at boot.

## Interpretation

- Secure the local VM account before exposing SSH or another service. `passwd` prompts for the new password without echoing it; it does not reveal or verify a remote account credential.
- Check whether a service is running and listening before assuming it is reachable. A local listener check does not confirm a remote firewall path.
- Secure the Kali VM before enabling a network service. The video warns that its old course image used a default root password; that credential is historical and should not be reused.

## Exam workflow

1. **Secure the local account before enabling access:**

   ```bash
   passwd
   ```

Enter the current password if prompted, then the new password twice. Input is not echoed. This changes the local account password.

2. **Start SSH only if the lab needs it:**

   ```bash
   sudo systemctl start ssh
   ```

The transcript says the instructor starts SSH but does not capture the exact start syntax; this is the current systemd-style equivalent. Check availability with `systemctl status ssh` and confirm a listening socket with `ss -lntp`.

3. **Limit exposure:** stop SSH when no longer needed with `sudo systemctl stop ssh`. Do not assume local service state proves access from another host; check the intended network path separately.

## Commands
**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

### Change the local Kali password (shown in the transcript)

```bash
passwd
```

Prompts interactively for the current and new password. The transcript then starts SSH without giving a terminal command; current Kali systems commonly use systemd:

```bash
sudo systemctl start ssh
systemctl status ssh
ss -lntp
sudo systemctl stop ssh
```

The status and socket checks are supplemental verification. `ss -lntp` lists listening TCP sockets and owning processes; a local listener does not establish remote reachability. These are Kali VM administration steps, not target-side exam commands.


## References

- [Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)

[← Finding Files](002%20-%20Finding%20Files%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [SSH Service →](004%20-%20SSH%20Service%20%E2%80%94%20OSCP%20Study%20Summary.md)
