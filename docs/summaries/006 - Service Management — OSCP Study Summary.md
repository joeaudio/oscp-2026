---
title: "Service Management — OSCP Study Summary"
clip: pwk-006
tags:
  - oscp/pwk-video
  - oscp/service-management
---
# Service Management — OSCP Study Summary

[← HTTP Service](005%20-%20HTTP%20Service%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Boot Persistence →](007%20-%20Boot%20Persistence%20%E2%80%94%20OSCP%20Study%20Summary.md)

**Search tags:** #oscp/clip/pwk-006 #oscp/service-management

## Contents

- [Summary](#summary)
- [Interpretation](#interpretation)
- [Exam workflow](#exam-workflow)
- [Commands](#commands)
- [References](#references)

## Summary

- If needed on a legacy Kali image, call an init script directly as `/etc/init.d/NAME ACTION`; the wrapper and script forms perform the corresponding start, stop, or restart operation.
- `service NAME ACTION` is a wrapper; `/etc/init.d/NAME ACTION` invokes a legacy init script directly.
- Use the right script name and action; a successful start message still does not prove a network listener is reachable.
- This is legacy Kali administration, not an exam target workflow. No exact IppSec video or Hacker Blueprint recommended machine match is verified.
- **Choose the service:** use its actual init-script name, such as `ssh` or `apache2`.

## Interpretation

- The direct init-script form shown is `/etc/init.d/ssh start` or `/etc/init.d/ssh stop`; Apache can also be restarted with `/etc/init.d/apache2 restart` (transcript, lesson).
- Use the right script name and action; a successful start message still does not prove a network listener is reachable.
- This is legacy Kali administration, not an exam target workflow. No exact IppSec video or Hacker Blueprint recommended machine match is verified.

## Exam workflow

1. **Confirm the init script exists:**

   ```bash
   ls -l /etc/init.d/ssh /etc/init.d/apache2
   ```

This checks the legacy script paths; newer Kali installations may use systemd instead.

2. **Start or stop SSH as required:**

   ```bash
   sudo /etc/init.d/ssh start
   sudo /etc/init.d/ssh stop
   ```

The action runs the corresponding init script. The returned message is not proof that the network socket is reachable.

3. **Restart Apache when configuration changes require it:**

   ```bash
   sudo /etc/init.d/apache2 restart
   ```

4. **Verify the resulting service state:**

   ```bash
   systemctl status ssh --no-pager
   ss -lntp
   ```

Confirm the expected service state and listening port, then test the intended client path if remote access matters. Use these only for local Kali VM administration.

## Commands
**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

The clip directly demonstrates the legacy init-script forms. Current systemd checks below are supplemental; use the service manager available on the Kali installation.

```bash
sudo /etc/init.d/ssh start
sudo /etc/init.d/ssh stop
sudo /etc/init.d/apache2 restart
systemctl status ssh --no-pager
ss -lntp
```

The first three commands match the transcript's service actions. `systemctl status` and `ss -lntp` verify state and listening TCP sockets; neither proves remote reachability. These are local administration commands, not target exploitation steps.


## References

- [Current OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)

[← HTTP Service](005%20-%20HTTP%20Service%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Boot Persistence →](007%20-%20Boot%20Persistence%20%E2%80%94%20OSCP%20Study%20Summary.md)
