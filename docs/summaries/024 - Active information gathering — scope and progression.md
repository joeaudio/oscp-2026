---
title: "Active information gathering — scope and progression"
clip: pwk-024
tags:
  - oscp/pwk-video
  - oscp/overview
---
# Active information gathering — scope and progression

[← GHDB](023%20-%20GHDB%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [DNS Enumeration →](025%20-%20DNS%20Enumeration%20%E2%80%94%20OSCP%20Study%20Summary.md)

**Search tags:** #oscp/clip/pwk-024 #oscp/bok/information-gathering/active #oscp/overview

## Contents

- [Summary](#summary)
- [Interpretation](#interpretation)
- [Exam workflow](#exam-workflow)
- [Commands](#commands)
- [References](#references)

## Summary

- After public research, move to authorized direct probes: host discovery, port scanning, service enumeration, then focused vulnerability checks, while preserving evidence.
- Use active information gathering only after confirming written authorization and exact target scope; these methods contact target systems directly.
- Progress from known in-scope hosts to ports, then identify services, and run only focused vulnerability checks justified by service evidence.
- Save commands and outputs as you work. A scan result is an observation to investigate, not proof of exploitability.
- Begin the technical sequence with [PWK 25 — DNS Enumeration](025%20-%20DNS%20Enumeration%20—%20OSCP%20Study%20Summary.md).

## Interpretation

- **Scope first:** list authorized IPs/domains, excluded ranges, and the testing window. Do not probe arbitrary Internet hosts.
- **Ask one narrow question per stage:** identify responsive hosts, find open ports, determine services/versions, then select a focused check.
- **Preserve evidence:** save the exact command, target, output, and time; use results to choose the next check rather than repeating broad scans.
- The clip’s practical value is the transition point: once passive research yields an in-scope host, validate it with direct probes and preserve the results before choosing service-specific enumeration. Continue with [[25 - DNS Enumeration|PWK 25 — DNS Enumeration]].

## Exam workflow

1. **Confirm the target is in scope** and create a directory for scan evidence.
2. **Discover hosts when a range is assigned:**

   ```bash
   mkdir -p scans
   nmap -sn -n -T3 -oA scans/hosts 192.0.2.0/24
   ```

Replace the documentation range with the assigned range. `-sn` performs host discovery, `-n` skips DNS lookups, `-T3` uses moderate timing, and `-oA` saves results in three formats. If one host is assigned, use that host directly.

3. **Scan ports and identify services** with the staged workflow in [[34 - Nmap|PWK 34]]. Prioritize discovered ports and save each result separately.
4. **Choose focused enumeration** from service evidence; run vulnerability checks only when a specific service/configuration clue justifies them.
5. **Document findings and next actions.** A detected service or scanner result is not automatically a verified vulnerability.

## Commands
**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

For an assigned subnet, host discovery is the first direct probe. This supplemental example shows the scope check and evidence capture; follow [[34 - Nmap|PWK 34]] for port and service enumeration.

```bash
mkdir -p scans
nmap -sn -n -T3 -oA scans/hosts 192.0.2.0/24
```

Replace the documentation range with an authorized range. `-sn` checks host availability without port scanning, `-n` disables DNS lookups, `-T3` uses moderate timing, and `-oA` saves multiple output formats.


## References

- Nmap lesson and staged workflow
- [OffSec OSCP+ Body of Knowledge](https://help.offsec.com/hc/en-us/articles/38543335188756-OSCP-Body-of-knowledge)
- [Current OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)

[← GHDB](023%20-%20GHDB%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [DNS Enumeration →](025%20-%20DNS%20Enumeration%20%E2%80%94%20OSCP%20Study%20Summary.md)
