---
title: "Metasploit Framework — Windows Session Privileges and UAC"
clip: pwk-129
tags:
  - oscp/pwk-video
  - oscp/post-exploitation
---
# Metasploit Framework — Windows Session Privileges and UAC

[← Metasploit: Port a Verified Exploit to a Module](128%20-%20Metasploit%20Framework%20%E2%80%94%20Port%20a%20Verified%20Exploit%20to%20a%20Module.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Antivirus: Detection Testing and Limits →](130%20-%20Antivirus%20Avoidance%20%E2%80%94%20Detection%20Testing%20and%20Limits.md)

**Search tags:** #oscp/clip/pwk-129 #oscp/bok/metasploit-framework #oscp/post-exploitation

## Contents

- [Summary](#summary)
- [Interpretation](#interpretation)
- [Exam workflow](#exam-workflow)
- [Commands](#commands)
- [References](#references)

## Summary

- On Windows, an account in Administrators may still run with a UAC-filtered token. The clip compares `getuid` and `getprivs`, showing why group membership alone does not prove the session can perform elevated actions.
- The lab's hash-dump attempt fails under the restricted process token; after a UAC bypass it still lacks SYSTEM-level context, requiring a separate SYSTEM process for that specific module.
- Treat these as distinct privilege levels: user identity, elevated administrator token, and SYSTEM. Verify the token and required privilege for each action instead of assuming one step grants all access.
- The bypass and credential-dumping sequence is a legacy lab demonstration, not a general exam workflow. Use only actions permitted by current rules and the assessment objective.

## Interpretation

- `getuid` identifies the session account; `getprivs` lists privileges available to the process. A failed action may indicate insufficient token privileges rather than a bad target.
- A UAC bypass can create another session with a different token; compare session IDs and identity/privileges rather than assuming the original session changed.
- Hash extraction requires appropriate SYSTEM-level context in the demonstrated tool path. Do not repeatedly rerun it without meeting that prerequisite.

## Exam workflow

1. In an authorized Windows lab session, record the session ID, `getuid`, and `getprivs` before choosing a post-exploitation action.
2. Compare the effective token to the exact prerequisite of the intended action; do not equate Administrators group membership with an elevated token.
3. If denied, record the error and reassess privilege requirements. Use a UAC technique only when explicitly in scope and permitted; verify any new session separately.
4. For actions requiring SYSTEM, confirm the process/session actually has that context before proceeding. Avoid credential-dumping actions unless specifically required and authorized.
5. Keep both sessions identifiable and close them when finished; verify the final access claim from the session evidence.

## Commands
**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

The safe Meterpreter checks shown in this lesson are:

```text
sessions -l
getuid
getprivs
```

Run `getuid` and `getprivs` inside the selected session. They identify the current account/token context; they do not elevate privileges. The UAC bypass and hash-dumping commands are omitted because the useful exam lesson is to verify privilege prerequisites and follow current tool rules.


## References

- [Current OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)

[← Metasploit: Port a Verified Exploit to a Module](128%20-%20Metasploit%20Framework%20%E2%80%94%20Port%20a%20Verified%20Exploit%20to%20a%20Module.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Antivirus: Detection Testing and Limits →](130%20-%20Antivirus%20Avoidance%20%E2%80%94%20Detection%20Testing%20and%20Limits.md)
