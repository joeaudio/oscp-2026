---
title: "Wireshark — OSCP Study Summary"
clip: pwk-019
tags:
  - oscp/pwk-video
  - oscp/wireshark
---
# Wireshark — OSCP Study Summary

[← Ncat](018%20-%20Ncat%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Passive Information Gathering →](020%20-%20Passive%20Information%20Gathering%20%E2%80%94%20Public%20Research.md)

**Search tags:** #oscp/clip/pwk-019 #oscp/wireshark

## Contents

- [Summary](#summary)
- [Interpretation](#interpretation)
- [Exam workflow](#exam-workflow)
- [Commands](#commands)
- [References](#references)

## Summary

- Capture the lab VPN traffic to the Windows host on TCP/4444, follow the plain Netcat stream to read shell commands, then repeat with Ncat SSL and compare the application data.
- Use a capture filter to limit packets before capture and a display filter to inspect the saved trace; these are different filters and use different syntax.
- Cleartext application commands can be visible in a TCP stream. TLS hides application payload from a passive observer but still exposes connection metadata; encryption does not guarantee evasion of detection.
- A packet capture shows only traffic visible at the chosen interface and capture point. Select the lab VPN interface and confirm the test connection traverses it.

## Interpretation

- Capture filter `host 192.0.2.20 and tcp port 4444` limits capture to either direction between that host and TCP/4444. Use the actual authorized lab endpoint.
- Display filter `tcp.port == 4444` narrows packets already captured; it does not alter what was captured.
- Follow TCP Stream reconstructs one TCP conversation. In cleartext, shell input/output can be readable; in TLS, application data is encrypted, while IPs, port, timing, and packet lengths remain visible.
- The clip's inference that SSL reduces IDS detection is too broad. TLS protects data confidentiality; it does not hide a connection or make it undetectable.

## Exam workflow

1. **Select the interface carrying the authorized lab traffic** (the course uses its lab VPN interface), then set the capture filter:

   ```text
   host 192.0.2.20 and tcp port 4444
   ```

Replace the documentation IP with the lab host. This capture filter limits packets recorded to the selected host and TCP port.

2. **Start capture and create one controlled test connection.** First use the plain Netcat lab connection, then stop and save that capture so the two test cases stay separate.

3. **Filter and inspect the cleartext stream.** Apply the display filter `tcp.port == 4444`, select the connection, and use **Follow → TCP Stream**. Record whether shell commands and replies are readable.

4. **Repeat with the Ncat TLS lab connection.** Use the same interface and capture filter, but save it separately. Apply the display filter and follow the stream; verify the application payload is not readable as cleartext.

5. **Interpret only what the capture proves.** TLS hides the payload from this passive capture; endpoints, port, timing, and packet sizes remain visible. Do not claim the traffic evaded detection.

## Commands
**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

The clip uses Wireshark's interface and menus. These are the exact filter expressions for the lab demonstration, with the host replaced by a documentation address.

### Capture filter — set before capture

```bash
host 192.0.2.20 and tcp port 4444
```

This is capture-filter syntax. It records TCP traffic to/from the specified host on port 4444; replace the IP with the controlled lab machine.

### Display filter — apply after capture

```bash
tcp.port == 4444
```

This is display-filter syntax, not a capture filter. After applying it, select the connection and use **Follow → TCP Stream** to inspect the conversation. Cleartext may be readable; TLS application data should be encrypted, although metadata remains visible.


## References

- [Wireshark User's Guide — capture filters](https://www.wireshark.org/docs/wsug_html_chunked/ChCapCaptureFilterSection.html)
- [Wireshark User's Guide — display filters](https://www.wireshark.org/docs/wsug_html_chunked/ChWorkBuildDisplayFilterSection.html)
- [Current OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)

[← Ncat](018%20-%20Ncat%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Passive Information Gathering →](020%20-%20Passive%20Information%20Gathering%20%E2%80%94%20Public%20Research.md)
