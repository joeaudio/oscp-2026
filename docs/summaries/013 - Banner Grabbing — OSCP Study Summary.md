---
title: "Banner Grabbing — OSCP Study Summary"
clip: pwk-013
tags:
  - oscp/pwk-video
  - oscp/banner-grabbing
---
# Banner Grabbing — OSCP Study Summary

[← Netcat](012%20-%20Netcat%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Netcat Chat →](014%20-%20Netcat%20Chat%20%E2%80%94%20OSCP%20Study%20Summary.md)

**Search tags:** #oscp/clip/pwk-013 #oscp/banner-grabbing

## Contents

- [Summary](#summary)
- [Interpretation](#interpretation)
- [Exam workflow](#exam-workflow)
- [Commands](#commands)
- [References](#references)

## Summary

- Connect to the lab mail server on TCP/25, /110, and /143; compare SMTP, POP3, and IMAP greetings, then send SMTP `HELP` to inspect supported commands. Treat banners as fingerprinting leads and corroborate product/version details before selecting follow-up enumeration.

## Interpretation

- SMTP/25 returned a greeting and `HELP` listed supported commands; POP3/110 prompted for credentials; IMAP/143 disclosed a more detailed server/version banner.
- A banner is a fingerprinting clue, not proof of a vulnerable version. Confirm it with protocol-aware checks and current product documentation before choosing an exploit path.
- Do not repeat the clip's failed `bob`/`bob` login attempt as a generic enumeration step. Use credentials only when they are authorized and supported by evidence.

## Exam workflow

1. **Connect to a port already identified in scope.** For the lab's SMTP example:

   ```bash
   nc -nv 192.0.2.10 25
   ```

Record the greeting. `-n` skips lookups; `-v` reports connection status. A greeting supports service identification but does not prove a vulnerability.

2. **Send a harmless protocol request when appropriate.** At the SMTP prompt, type `HELP`; note the returned command list and any unusual server-specific text.

3. **Compare other mail protocol greetings without guessing passwords:**

   ```bash
   nc -nv 192.0.2.10 110
   nc -nv 192.0.2.10 143
   ```

POP3/110 may prompt for credentials; IMAP/143 may expose a product/version string. Record exact responses and close the session safely.

4. **Choose the next check from the evidence.** Confirm the product/version using a reliable source, then follow that service's enumeration guidance. Do not infer an exploit from a banner alone.

## Commands
**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

Use these commands against ports already found on an authorized target. The transcript uses a lab mail server; its historical banners and credentials are not general values.

### SMTP greeting and harmless help request (PWK 13 lab sequence)

```bash
nc -nv 192.0.2.10 25
```

At the prompt, enter `HELP` only if the service accepts it. The response can reveal supported commands; record it as a lead.

### POP3 and IMAP greetings (PWK 13 lab sequence)

```bash
nc -nv 192.0.2.10 110
nc -nv 192.0.2.10 143
```

Replace the documentation IP with the authorized host. A prompt for credentials is not a reason to guess them. A product/version banner guides follow-up research but must be corroborated.


## References

- [OffSec Authoritative References List](https://help.offsec.com/hc/en-us/articles/37192004980628-Authoritative-References-List-OSCP)
- [Current OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)

[← Netcat](012%20-%20Netcat%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Netcat Chat →](014%20-%20Netcat%20Chat%20%E2%80%94%20OSCP%20Study%20Summary.md)
