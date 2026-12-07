---
title: "Null Sessions — OSCP Study Summary"
clip: pwk-040
tags:
  - oscp/pwk-video
  - oscp/null-sessions
---
# Null Sessions — OSCP Study Summary

[← SMB Enumeration](039%20-%20SMB%20Enumeration%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Enum4Linux →](041%20-%20Enum4Linux%20%E2%80%94%20OSCP%20Study%20Summary.md)

**Search tags:** #oscp/clip/pwk-040 #oscp/bok/information-gathering/active #oscp/null-sessions

## Contents

- [Summary](#summary)
- [Interpretation](#interpretation)
- [Exam workflow](#exam-workflow)
- [Commands](#commands)
- [References](#references)

## Summary

- Connect to the Windows 2000 lab SMB/RPC service with an empty username/password, then query `srvinfo`, `enumdomusers`, and `getdompwinfo` for host, account, and policy information.
- Record whether the anonymous login succeeds and exactly which queries return data. A failed null session is a result; continue with authorized credentials or another service lead.
- The `min_password_length: 3` line belongs to the historical lab; it is not a current target finding or a recommendation. See the SMB command sheet.
- `rpcclient` is not named in the current Exam Guide; do not infer exam permission from the course clip. Use only on an in-scope SMB host and follow the current guide.

## Interpretation

- A null session is an SMB/RPC connection with no username/password. Modern configurations commonly reject it; legacy systems or misconfigurations may permit limited information queries.
- `srvinfo` reports server information, `enumdomusers` lists domain users if allowed, and `getdompwinfo` queries password policy. A command can fail even after the connection succeeds.
- The observed minimum password length of 3 is an old lab configuration, not an expected or current finding. Report only the target's actual response.
- `rpcclient` is not named in the current Exam Guide; check current scope and rules before use.

## Exam workflow

1. **Confirm SMB/139 or 445 is open on an in-scope host.** Use the host and port mapping from the SMB discovery step.
2. **Attempt an anonymous RPC connection:**

   ```bash
   rpcclient -U "" -N 192.0.2.10
   ```

Replace the documentation IP with the authorized host. `-U ""` supplies an empty username and `-N` suppresses the password prompt. A connection failure means this null-session path was not available.

3. **If connected, run one relevant query at a time:**

   ```text
   srvinfo
   enumdomusers
   getdompwinfo
   ```

Record which commands succeed and the data returned. A successful connection does not mean every query is permitted.

4. **Exit and document the result.** Treat the historical three-character policy as lab evidence only. If anonymous access fails, record that and continue with authorized credentials or another service lead.

## Commands
**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

Use only on an authorized host with SMB/RPC in scope. The connection and queries match the course workflow; the example IP is reserved documentation space.

### Connect with an empty username and no password

```bash
rpcclient -U "" -N 192.0.2.10
```

If the interactive prompt appears instead, submit an empty password only when authorized.

### Queries inside the `rpcclient` prompt

```bash
srvinfo
enumdomusers
getdompwinfo
```

`srvinfo` requests server details; `enumdomusers` requests account names; `getdompwinfo` requests domain password policy. Each query may be denied independently.


## References

- [OffSec OSCP+ Body of Knowledge](https://help.offsec.com/hc/en-us/articles/38543335188756-OSCP-Body-of-knowledge)
- [rpcclient manual](https://www.samba.org/samba/docs/current/man-html/rpcclient.1.html)
- [Current OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)

[← SMB Enumeration](039%20-%20SMB%20Enumeration%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Enum4Linux →](041%20-%20Enum4Linux%20%E2%80%94%20OSCP%20Study%20Summary.md)
