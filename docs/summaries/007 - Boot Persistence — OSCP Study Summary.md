---
title: "Boot Persistence — OSCP Study Summary"
clip: pwk-007
tags:
  - oscp/pwk-video
  - oscp/boot-persistence
---
# Boot Persistence — OSCP Study Summary

[← Service Management](006%20-%20Service%20Management%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Bash Shell →](008%20-%20Bash%20Shell%20%E2%80%94%20OSCP%20Study%20Summary.md)

**Search tags:** #oscp/clip/pwk-007 #oscp/boot-persistence

## Contents

- [Summary](#summary)
- [Interpretation](#interpretation)
- [Exam workflow](#exam-workflow)
- [Commands](#commands)
- [References](#references)

## Summary

- Learn how the course-era Kali VM configures a service to start at boot, and recognize that this leaves a network service exposed after reboot.
- Boot enablement persists a service choice across reboots; it is different from starting a service for the current session.
- Persistent SSH or HTTP can expose the VM after reboot, so enable only services needed for the lab.
- Verify both the configuration and the post-reboot listener; the course clip shows neither reboot verification nor a cleanup command.
- This is historical Kali service administration, not a direct OSCP objective. No exact IppSec video or Hacker Blueprint recommended machine match is verified.

## Interpretation

- Boot enablement persists a service choice across reboots; it is different from starting a service for the current session.
- Persistent SSH or HTTP can expose the VM after reboot, so enable only services needed for the lab.
- Verify both the configuration and the post-reboot listener; the course clip shows neither reboot verification nor a cleanup command.
- This is historical Kali service administration, not a direct OSCP objective. No exact IppSec video or Hacker Blueprint recommended machine match is verified.

## Exam workflow

1. **Choose only a service that must start after reboot.** SSH is useful for remote administration; enabling HTTP also makes the web server return after boot.
2. **Check the legacy init scripts and enable the required services:**

   ```bash
   ls -l /etc/init.d/ssh /etc/init.d/apache2
   sudo update-rc.d ssh enable
   sudo update-rc.d apache2 enable
   ```

The two `update-rc.d` commands are the course examples for SysV init. The `ls` check confirms the expected init-script names exist.

3. **Verify the startup configuration, then reboot only the lab VM:**

   ```bash
   ls -l /etc/rc*.d/*ssh /etc/rc*.d/*apache2 2>/dev/null
   sudo reboot
   ```

Run `systemctl is-enabled ssh apache2` after reboot where systemd is used, then check listeners with `ss -lntp`. The video does not verify post-reboot state; verify it on your own lab image before relying on persistence.

4. **Remove unnecessary persistence** after the lab by disabling the service with the init system available on that VM.

## Commands
**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

### Legacy SysV init commands shown in the clip

```bash
sudo update-rc.d ssh enable
sudo update-rc.d apache2 enable
```

These request boot persistence on the course-era Kali image. They do not prove either service will start on a modern system or after reboot. Verify the active init system and resulting service state before relying on them.

### Supplemental verification on a current lab VM

```bash
systemctl is-enabled ssh apache2
systemctl status ssh apache2 --no-pager
ss -lntp
```

The first command reports boot-enable state, the second current service state, and `ss -lntp` lists listening TCP sockets. Local service state is distinct from remote reachability. This is local lab administration, not target-side exam work.


## References

- [Debian `update-rc.d` manual](https://manpages.debian.org/bookworm/init-system-helpers/update-rc.d.8.en.html)
- [Current OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)

[← Service Management](006%20-%20Service%20Management%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Bash Shell →](008%20-%20Bash%20Shell%20%E2%80%94%20OSCP%20Study%20Summary.md)
