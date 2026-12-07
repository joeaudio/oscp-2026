---
title: "Metasploit Framework — Auxiliary Modules"
clip: pwk-116
tags:
  - oscp/pwk-video
  - oscp/auxiliary-modules
---
# Metasploit Framework — Auxiliary Modules

[← Metasploit: Console and Core Components](115%20-%20Metasploit%20Framework%20%E2%80%94%20Console%20and%20Core%20Components.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Metasploit: SNMP Enumeration →](117%20-%20Metasploit%20Framework%20%E2%80%94%20SNMP%20Enumeration.md)

**Search tags:** #oscp/clip/pwk-116 #oscp/bok/metasploit-framework #oscp/auxiliary-modules

## Contents

- [Summary](#summary)
- [Interpretation](#interpretation)
- [Exam workflow](#exam-workflow)
- [Commands](#commands)
- [References](#references)

## Summary

- Auxiliary modules perform supporting tasks such as service discovery, protocol enumeration, and information gathering; they do not all exploit a vulnerability.
- Use `search` to narrow the module list, inspect a candidate with `info`, and review `show options` before setting a target or running it.
- The clip uses `show auxiliary` to display the catalog and names Gather and Scanner categories; it runs no module and establishes no target result.
- Metasploit module use is subject to the current exam target limit. Listing modules and reading metadata are local console operations; running a module against a host is an assessment action.

## Interpretation

- Module names describe broad function, not safety or exam permission. Read the description, references, required options, and whether it sends probes, authenticates, or changes state.
- Use `show auxiliary` for the catalog and `search <term>` to narrow it. A listing is not a scan result.

## Exam workflow

1. Start `msfconsole`; list or search auxiliary modules relevant to evidence already collected.
2. Select a candidate in an authorized lab and run `info` and `show options`; verify behavior, required values, and target scope.
3. Set only the intended host and required options. Before `run`, confirm the current Exam Guide permits Metasploit for that target.
4. Interpret output as evidence from that module and input only; corroborate findings with an allowed independent check.

## Commands
**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

Start the console, then inspect the auxiliary catalog and a specific candidate. The video itself shows `show auxiliary`; `search` and `info` are practical follow-up commands.

```text
msfconsole
show auxiliary
search snmp
info auxiliary/scanner/snmp/snmp_enum
```

Do not run a module until you have confirmed its behavior, inputs, target scope, and exam permission.


## References

- [Current OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)

[← Metasploit: Console and Core Components](115%20-%20Metasploit%20Framework%20%E2%80%94%20Console%20and%20Core%20Components.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Metasploit: SNMP Enumeration →](117%20-%20Metasploit%20Framework%20%E2%80%94%20SNMP%20Enumeration.md)
