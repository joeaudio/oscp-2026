---
title: "Python Port — OSCP Study Summary"
clip: pwk-045
tags:
  - oscp/pwk-video
  - oscp/python-port
---
# Python Port — OSCP Study Summary

[← VRFY Script](044%20-%20VRFY%20Script%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [SNMP Enumeration →](046%20-%20SNMP%20Enumeration%20%E2%80%94%20OSCP%20Study%20Summary.md)

**Search tags:** #oscp/clip/pwk-045 #oscp/bok/information-gathering/active #oscp/python-port

## Contents

- [Summary](#summary)
- [Interpretation](#interpretation)
- [Exam workflow](#exam-workflow)
- [Commands](#commands)
- [References](#references)

## Summary

- The Python 2 client accepts one username, connects to TCP/25, reads the SMTP greeting, sends `VRFY <username>`, prints the response, and closes the socket.
- Compare the outputs for `bob` and `idontexist`: the lab returns different `250` and `550` replies, demonstrating account disclosure by that server—not successful authentication.
- Understand the request/response sequence before adapting a helper: this displayed Python 2 client has no timeout or exception handling, and the video’s file-driven extension is an exercise rather than a demonstrated bulk workflow.

## Interpretation

- Argument validation prevents a malformed invocation; `connect()` establishes the TCP session; the first `recv()` reads the banner; `send()` transmits a CRLF-terminated SMTP command; the next `recv()` captures the reply; `close()` releases the socket.
- `recv(1024)` means “read up to 1,024 bytes,” not “read a complete response.” Network programs need timeouts and response handling before they are reliable beyond this simple lab demonstration.
- Use different server replies as evidence of disclosure only for the tested names and service. A `250` response is not a password or proof of login.

## Exam workflow

1. Confirm TCP/25 is open on the authorized target and that the service accepts `VRFY` (see [PWK 43 — SMTP Enumeration](043%20-%20SMTP%20Enumeration%20—%20OSCP%20Study%20Summary.md)).
2. In the course script from the linked lesson, set `TARGET` to the lab host and run the client once for the candidate shown in the clip:

   ```bash
   python2 vrfy.py bob
   ```

Python 2 is historical here; use the interpreter available in the course lab. The script takes only a username argument because its target is set inside the source.
3. Run a controlled nonexistent name to compare behavior:

   ```bash
   python2 vrfy.py idontexist
   ```

4. Compare the greeting and complete SMTP replies. Record a difference as account-disclosure evidence only; do not infer credentials or mailbox access.
5. If adapting the client, add a connection timeout, handle connection errors, and read protocol responses safely before considering any automation. Keep tests small and authorized.

## Commands
**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

Run the lesson’s Python 2 client for one candidate at a time after setting its `TARGET` value to the authorized lab host:

```bash
python2 vrfy.py bob
python2 vrfy.py idontexist
```

These commands use the two example inputs from the clip. The target is hard-coded in the source script; update it to an authorized host first. The client is a historical learning example, not a current exam requirement; do not use the suggested file-driven extension without confirming scope and assessment rules.


## References

- [BOK](https://help.offsec.com/hc/en-us/articles/38543335188756-OSCP-Body-of-knowledge)
- [Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)
- [OffSec OSCP+ Body of Knowledge](https://help.offsec.com/hc/en-us/articles/38543335188756-OSCP-Body-of-knowledge)
- [OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)
- [Current OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)

[← VRFY Script](044%20-%20VRFY%20Script%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [SNMP Enumeration →](046%20-%20SNMP%20Enumeration%20%E2%80%94%20OSCP%20Study%20Summary.md)
