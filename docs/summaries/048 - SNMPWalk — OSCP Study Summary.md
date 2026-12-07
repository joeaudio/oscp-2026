---
title: "SNMPWalk — OSCP Study Summary"
clip: pwk-048
tags:
  - oscp/pwk-video
  - oscp/snmpwalk
---
# SNMPWalk — OSCP Study Summary

[← SNMP MiB](047%20-%20SNMP%20MiB%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Vulnerability Scanning →](049%20-%20Vulnerability%20Scanning%20%E2%80%94%20Focused%20Checks%20and%20Risk.md)

**Search tags:** #oscp/clip/pwk-048 #oscp/bok/information-gathering/active #oscp/snmpwalk

## Contents

- [Summary](#summary)
- [Interpretation](#interpretation)
- [Exam workflow](#exam-workflow)
- [Commands](#commands)
- [References](#references)

## Summary

- The clip first walks the entire Windows SNMP MIB and gets overwhelming output, then narrows queries to running programs, open TCP ports, installed software, and hotfixes. Use OIDs tied to a specific question.
- With an authorized read community, query specific branches for running programs (`192.0.2.1.192.0.2.3.2.1.2`), TCP local ports (`192.0.2.1.192.0.2.2.1.3`), or installed software (`192.0.2.1.192.0.2.4.3.1.2`). These can reveal host context for later enumeration.
- A returned value proves only that the SNMP service disclosed that value to the tested query. It does not establish exploitability, credentials, or write access.

## Interpretation

- Begin with a narrow OID based on the question; use the PWK 47 OID list rather than guessing arbitrary tree branches.
- A complete MIB walk can create a large, noisy output. Narrow requests make it easier to spot service versions, software/hotfixes, process names, or host ports relevant to the next step.
- The lab’s `public` string is an example of a readable community, not a universal default. Use only known or explicitly authorized community values.
- Cross-check returned details where practical. A process name or port is an enumeration lead, not a vulnerability finding by itself.

## Exam workflow

1. Confirm the authorized host responds to SNMP and that you have a read community permitted for testing.
2. Ask one focused question. For example, list running program names:

   ```bash
   snmpwalk -v1 -c public 192.0.2.30 192.0.2.1.192.0.2.3.2.1.2
   ```

Replace the host and community with authorized values. The OID is the running-program branch from PWK 47.
3. For local TCP-port information, query `192.0.2.1.192.0.2.2.1.3`; for installed software, query `192.0.2.1.192.0.2.4.3.1.2`. Save output and inspect names/values that guide the next enumeration step.
4. Avoid a whole-tree walk unless you have a specific reason and can manage the output. A nonresponse can indicate an invalid community, unsupported OID, filtering, or service behavior—not necessarily that the host lacks the data.

## Commands
**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

The clip uses SNMPv1 with the lab’s `public` read community. These focused queries are more useful than dumping the full tree. Change the community and IP to authorized values only.

```bash
snmpwalk -v1 -c public 192.0.2.30 192.0.2.1.192.0.2.3.2.1.2
snmpwalk -v1 -c public 192.0.2.30 192.0.2.1.192.0.2.2.1.3
snmpwalk -v1 -c public 192.0.2.30 192.0.2.1.192.0.2.4.3.1.2
```

The OIDs request process names, TCP local ports, and installed software respectively. Use only a known/authorized community; `public` is the course-lab value, not a general credential guess. See [PWK 47 — SNMP MIB](047%20-%20SNMP%20MiB%20—%20OSCP%20Study%20Summary.md) for the OID meanings.


## References

- [BOK](https://help.offsec.com/hc/en-us/articles/38543335188756-OSCP-Body-of-knowledge)
- [Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)
- [OffSec OSCP+ Body of Knowledge](https://help.offsec.com/hc/en-us/articles/38543335188756-OSCP-Body-of-knowledge)
- [OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)
- [Current OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)

[← SNMP MiB](047%20-%20SNMP%20MiB%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Vulnerability Scanning →](049%20-%20Vulnerability%20Scanning%20%E2%80%94%20Focused%20Checks%20and%20Risk.md)
