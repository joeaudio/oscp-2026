---
title: "Metasploit Framework — Console and Core Components"
clip: pwk-115
tags:
  - oscp/pwk-video
  - oscp/metasploit
---
# Metasploit Framework — Console and Core Components

[← Port Redirection and Tunnelling: Proxychains](114%20-%20Port%20Redirection%20and%20Tunnelling%20%E2%80%94%20Proxychains.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Metasploit: Auxiliary Modules →](116%20-%20Metasploit%20Framework%20%E2%80%94%20Auxiliary%20Modules.md)

**Search tags:** #oscp/clip/pwk-115 #oscp/bok/metasploit-framework #oscp/metasploit

## Contents

- [Summary](#summary)
- [Interpretation](#interpretation)
- [Exam workflow](#exam-workflow)
- [Commands](#commands)
- [References](#references)

## Summary

- Metasploit groups auxiliary modules, exploits, payloads, post modules, and session/database functions behind `msfconsole`; `search`, `info`, `show options`, and `help` help identify what a module does before use.
- Payload choice determines how an exploit communicates (for example, reverse vs bind); verify target reachability, payload compatibility, and required options before any lab execution.
- In the current OSCP+ exam, Metasploit use is limited to one target, except `msfvenom` and multi-handler use as stated in the current Exam Guide. Prefer manual enumeration/exploitation when the workflow must cover other targets.
- This clip starts historical database services and opens the console, then runs `help`; it demonstrates setup and navigation, not a successful target action.

## Interpretation

- Starting PostgreSQL/Metasploit services is a local setup step and is not required just to learn console navigation; service names and initialization differ by Kali release.
- Use `search` to locate candidates, `info` to read module behavior/references, and `show options` to review required inputs. Do not select a module based only on a matching product name or version.
- Preserve notes and evidence outside the framework database as well; database-backed host/service records depend on the active workspace and database state.

## Exam workflow

1. Check the current Exam Guide and identify whether the target is the single target on which Metasploit is allowed; do not apply a Metasploit module to another target.
2. Start `msfconsole` and inspect `help`, `version`, and (if required) `db_status`; database initialization is release-specific.
3. For an authorized lab module, search by vulnerability/service, open `info <module>`, then `show options` and verify every required setting against evidence already collected.
4. Use only the permitted module against the permitted target; record the exact options, output, and result. Confirm success independently (for example, with a session identity check), not from a “started” message.
5. If the applicable exam workflow does not permit Metasploit for the target, use the corresponding manual method and keep any allowed `msfvenom`/multi-handler use within the guide's stated exception.

## Commands
**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

```bash
msfconsole
```

At the `msf6` prompt, these are read-only orientation commands:

```text
help
version
db_status
```

`db_status` is useful only when database-backed features are needed. The clip shows `help`; `version` and `db_status` are practical checks. Do not run a module until target scope and the current exam restriction are confirmed. Starting the database is version-specific; use Kali's installed service guidance rather than copying the clip's 2013 init scripts.


## References

- [Current OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)

[← Port Redirection and Tunnelling: Proxychains](114%20-%20Port%20Redirection%20and%20Tunnelling%20%E2%80%94%20Proxychains.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Metasploit: Auxiliary Modules →](116%20-%20Metasploit%20Framework%20%E2%80%94%20Auxiliary%20Modules.md)
