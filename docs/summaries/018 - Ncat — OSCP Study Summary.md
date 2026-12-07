---
title: "Ncat — OSCP Study Summary"
clip: pwk-018
tags:
  - oscp/pwk-video
  - oscp/ncat
---
# Ncat — OSCP Study Summary

[← Reverse Shell](017%20-%20Reverse%20Shell%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Wireshark →](019%20-%20Wireshark%20%E2%80%94%20OSCP%20Study%20Summary.md)

**Search tags:** #oscp/clip/pwk-018 #oscp/ncat

## Contents

- [Summary](#summary)
- [Interpretation](#interpretation)
- [Exam workflow](#exam-workflow)
- [Commands](#commands)
- [References](#references)

## Summary

- The lab listener uses Ncat `--allow` to restrict the connecting Kali address and `--ssl` to protect a Windows command shell; Kali connects with `--ssl`, then Wireshark is used to inspect the session.
- TLS encrypts application data in transit; it does not hide the endpoints, ports, timing, or packet sizes, and it does not guarantee avoidance of intrusion detection.
- The demonstrated `-e cmd.exe` remote shell is lab-only. Check current exam rules before choosing a shell or tool in an assessment.

## Interpretation

- `--allow` restricts which peer addresses Ncat accepts; use a lab address and test from both an allowed and disallowed client if validating the control.
- `--ssl` protects the session payload in transit, but network monitoring can still observe connection metadata and may identify TLS behavior.
- A successful client connection proves the listener accepted that connection; it does not independently prove the peer restriction or confidentiality. Verify both with a controlled second client and packet capture.
- The `-e cmd.exe` option attaches a shell and is implementation-specific. Treat the entire remote-shell example as isolated-lab only.

## Exam workflow

1. **On the Windows lab listener, allow only the controlled Kali address and enable TLS:**

   ```cmd
   ncat -nlvp 4444 -e cmd.exe --allow 192.0.2.5 --ssl
   ```

Replace `192.0.2.5` with the Kali lab address. `--allow` filters accepted peers; `--ssl` enables TLS; `-e cmd.exe` exposes a command prompt and is lab-only.

2. **From the allowed Kali lab client, connect with TLS:**

   ```bash
   ncat -nv 192.0.2.20 4444 --ssl
   ```

Replace the documentation IP with the controlled Windows listener. `-n` skips lookups and `-v` reports connection status. Check Ncat help for certificate and TLS behavior on the installed version.

3. **Verify the peer restriction and encryption independently.** Try a controlled disallowed client and confirm it is rejected. Capture the authorized connection in Wireshark; TLS application data should not appear as cleartext, but endpoints and traffic metadata remain visible.

4. **Close the lab listener and document both checks.** Do not describe encryption as IDS evasion or assume the command is permitted in an exam.

## Commands
**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

The clip's commands create a remote command shell and are for an isolated authorized lab only. Replace both documentation addresses; do not assume Ncat shell execution is exam-permitted.

### Windows lab listener: peer filter and TLS

```cmd
ncat -nlvp 4444 -e cmd.exe --allow 192.0.2.5 --ssl
```

Replace `192.0.2.5` with the controlled Kali address. `--allow` restricts peers, `--ssl` enables TLS, and `-e cmd.exe` attaches a shell.

### Kali lab client: TLS connection

```bash
ncat -nv 192.0.2.20 4444 --ssl
```

Replace the documentation IP with the controlled Windows listener address. `-n` skips name lookups and `-v` reports connection status. Validate the peer restriction and TLS separately.

### Verify the Windows lab shell context

```bash
ipconfig
```

This reports network configuration through the lab shell; it does not prove encryption or exam suitability.


## References

- [Nmap Ncat Reference Guide](https://nmap.org/book/ncat-man.html)
- [Ncat SSL guide](https://nmap.org/ncat/guide/ncat-ssl.html)
- [Current OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)

[← Reverse Shell](017%20-%20Reverse%20Shell%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Wireshark →](019%20-%20Wireshark%20%E2%80%94%20OSCP%20Study%20Summary.md)
