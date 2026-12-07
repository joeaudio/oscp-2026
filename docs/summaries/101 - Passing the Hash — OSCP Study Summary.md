---
title: "Passing the Hash — OSCP Study Summary"
clip: pwk-101
tags:
  - oscp/pwk-video
  - oscp/passing-the-hash
---
# Passing the Hash — OSCP Study Summary

[← WCE](100%20-%20WCE%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Password Profiling →](102%20-%20Password%20Profiling%20%E2%80%94%20OSCP%20Study%20Summary.md)

**Search tags:** #oscp/clip/pwk-101 #oscp/bok/password-attacks #oscp/passing-the-hash

## Contents

- [Summary](#summary)
- [Interpretation](#interpretation)
- [Exam workflow](#exam-workflow)
- [Commands](#commands)
- [References](#references)

## Summary

- Pass-the-hash authenticates with an NTLM hash without recovering its plaintext password; it is authentication, not cracking.
- The lesson exports an `LM:NTLM` pair and uses legacy `pth-winexe` over SMB to request a Windows command prompt. The utility is not named in the current Exam Guide, so this is historical lab practice, not a confirmed exam command.
- A remote prompt proves only that this account/hash authenticated to this host and that the client obtained a session; it does not prove reuse elsewhere.
- Preserve the authorized hash source, target, account, tool, and result. Treat the hash as a credential and do not expose it in notes/screenshots.

## Interpretation

- The hash is sent as authentication material; no plaintext recovery occurs.
- The demonstrated `pth-winexe` is a legacy patched client, and course presence does not establish exam permission. Check the current guide before using any pass-the-hash tool.
- If access succeeds, verify the remote command context and record the single tested host/account. A failure can reflect SMB reachability, account policy, hash order, or tool compatibility.

## Exam workflow

1. Confirm the hash and destination host are in scope, and that SMB authentication testing is allowed.
2. Check that the authorized artifact contains the correct `LM:NTLM` pair and account name; do not use OCR or a guessed hash.
3. In the isolated PWK lab, export the pair and invoke the legacy client against the single target shown below.
4. If a command prompt opens, run `whoami` or another benign identity check to record the remote account context.
5. Treat this as access to that host only. The specific `pth-winexe` command is not confirmed as permitted by the exam guide.

## Commands
**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

**Historical course lab only.** Replace the hash pair and documentation IP with authorized values; `pth-winexe` is not named in the current Exam Guide.

```bash
export SMBHASH='LM_HASH:NTLM_HASH'
pth-winexe -U 'Administrator' //192.0.2.10 cmd
```

At the returned Windows prompt, `whoami` checks the session identity. Do not use the literal `LM_HASH:NTLM_HASH`; substitute only the complete pair obtained through an authorized path. This legacy method is not an exam recommendation.


## References

- [OSCP+ Body of Knowledge](https://help.offsec.com/hc/en-us/articles/38543335188756-OSCP-Body-of-knowledge)
- [OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)
- [Current OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)

[← WCE](100%20-%20WCE%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Password Profiling →](102%20-%20Password%20Profiling%20%E2%80%94%20OSCP%20Study%20Summary.md)
