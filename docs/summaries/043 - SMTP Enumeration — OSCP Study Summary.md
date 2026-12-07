---
title: "SMTP Enumeration — OSCP Study Summary"
clip: pwk-043
tags:
  - oscp/pwk-video
  - oscp/smtp-enumeration
---
# SMTP Enumeration — OSCP Study Summary

[← SMB NSE Scripts](042%20-%20SMB%20NSE%20Scripts%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [VRFY Script →](044%20-%20VRFY%20Script%20%E2%80%94%20OSCP%20Study%20Summary.md)

**Search tags:** #oscp/clip/pwk-043 #oscp/bok/information-gathering/active #oscp/smtp-enumeration

## Contents

- [Summary](#summary)
- [Interpretation](#interpretation)
- [Exam workflow](#exam-workflow)
- [Commands](#commands)
- [References](#references)

## Summary

- Connect to the lab SMTP service on TCP/25, read its `220` Sendmail banner, then compare `VRFY bob` (`250`) with `VRFY idontexist` (`550`). These response codes are the lab's behavior, not universal results.
- Compare `VRFY bob` with `VRFY idontexist`: this lab returns `250` with an address for the first and `550 User unknown` for the second, showing that this server disclosed a difference for these inputs.
- A differing response is an account-enumeration lead, not proof of valid credentials or mailbox access. Record the exact codes/text and continue only with evidence-led, authorized checks.

## Interpretation

- The `220` greeting confirms an SMTP service answered; its Sendmail version string is a banner claim to corroborate, not proof of patch state.
- `VRFY` may disclose whether a mailbox/user exists, but servers can disable it, normalize responses, or behave differently for aliases. Interpret only the exact response observed on the tested host.
- A disclosed username can guide authorized enumeration. It does not validate a password or justify password guessing.

## Exam workflow

1. From the authorized service scan, confirm TCP/25 is open.
2. Connect and capture the greeting:

   ```bash
   nc -nv 192.0.2.20 25
   ```

Replace the documentation IP with the in-scope host. Note the `220` greeting and claimed software/version.
3. At the SMTP prompt, compare one candidate and one controlled nonexistent name:

   ```text
   VRFY bob
   VRFY idontexist
   ```

In the lesson lab, the responses were `250 2.1.5 <bob@…>` and `550 5.1.1 … User unknown`. Save the exact response; codes and behavior can vary by server.
4. Type `QUIT` to close cleanly. If `VRFY` is rejected or responses are indistinguishable, record that limitation and choose another evidence-backed SMTP check.
5. Treat any disclosed name as an enumeration lead, not as credentials or proof of access.

## Commands
**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

Connect interactively as in the clip, substituting the assigned in-scope host for the documentation address:

```bash
nc -nv 192.0.2.20 25
```

Enter these SMTP protocol commands one at a time at the Netcat prompt:

```text
VRFY bob
VRFY idontexist
QUIT
```

The lab returned `250` and `550` respectively; those responses are not universal guarantees. `nc` is not named in the Exam Guide, so check the current assessment tool rules before relying on it.


## References

- [OffSec OSCP+ Body of Knowledge](https://help.offsec.com/hc/en-us/articles/38543335188756-OSCP-Body-of-knowledge)

[← SMB NSE Scripts](042%20-%20SMB%20NSE%20Scripts%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [VRFY Script →](044%20-%20VRFY%20Script%20%E2%80%94%20OSCP%20Study%20Summary.md)
