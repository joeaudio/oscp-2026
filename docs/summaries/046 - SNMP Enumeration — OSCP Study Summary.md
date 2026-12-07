---
title: "SNMP Enumeration — OSCP Study Summary"
clip: pwk-046
tags:
  - oscp/pwk-video
  - oscp/snmp-enumeration
---
# SNMP Enumeration — OSCP Study Summary

[← Python Port](045%20-%20Python%20Port%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [SNMP MiB →](047%20-%20SNMP%20MiB%20%E2%80%94%20OSCP%20Study%20Summary.md)

**Search tags:** #oscp/clip/pwk-046 #oscp/bok/information-gathering/active #oscp/snmp-enumeration

## Contents

- [Summary](#summary)
- [Interpretation](#interpretation)
- [Exam workflow](#exam-workflow)
- [Commands](#commands)
- [References](#references)

## Summary

- The lesson introduces SNMP as a management protocol whose MIB can expose device/network data; legacy v1/v2c use weak community-string access and lack traffic encryption.
- SNMPv1/v2c community strings are transmitted without encryption and often configured weakly. On a local network, that can expose both management data and community strings to capture.
- During authorized service enumeration, check UDP/161 and then validate whether SNMP responds. A UDP scan may report `open|filtered`; no reply alone does not establish that SNMP is absent.
- Continue with [PWK 47 — SNMP MIB](047%20-%20SNMP%20MiB%20—%20OSCP%20Study%20Summary.md) to check UDP/161 and test explicitly authorized community strings before querying useful OIDs.

## Interpretation

- SNMP is valuable because the protocol is designed to expose management data. A readable MIB can reveal host and network details that guide later enumeration.
- Distinguish protocol risk from target evidence: the clip explains weak legacy configurations but demonstrates no target response, community string, or vulnerability.
- UDP probes are often ambiguous because there is no TCP-style handshake. Follow a suspected UDP/161 result with an SNMP-aware query rather than treating `open|filtered` as confirmation.
- SNMPv3 supports authentication and privacy features; do not apply the clip’s v1/v2c security description to every SNMP deployment.

## Exam workflow

1. Check the assigned target’s UDP/161 service as part of authorized enumeration, saving the scan output:

   ```bash
   sudo nmap -n -sU -sV -p 161 -oN scans/snmp-161.txt 192.0.2.30
   ```

Replace the documentation IP with the in-scope host. `-sU` selects UDP, `-p 161` narrows the probe, and `-sV` attempts service identification. UDP silence can produce `open|filtered`; it is inconclusive, not proof of a live SNMP agent.
2. If SNMP responds, proceed to [PWK 47](047%20-%20SNMP%20MiB%20—%20OSCP%20Study%20Summary.md) to test only authorized community strings and then query relevant OIDs.
3. Record the SNMP version, response, and data disclosed. Treat findings as leads for focused host/network enumeration, not as proof of compromise.

## Commands
**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

This clip is conceptual and shows no command. The following is a supplemental, narrowly scoped UDP/161 check that applies its enumeration context; continue to [[47 - SNMP MiB|PWK 47]] for SNMP-aware community and MIB queries.

```bash
sudo nmap -n -sU -sV -p 161 -oN scans/snmp-161.txt 192.0.2.30
```

Replace `192.0.2.30` with the authorized host. Interpret `open|filtered` as ambiguous and verify with an SNMP-aware request. Nmap is named by the current Exam Guide; use only authorized targets and assessment-permitted options.


## References

- [BOK](https://help.offsec.com/hc/en-us/articles/38543335188756-OSCP-Body-of-knowledge)
- [OffSec OSCP+ Body of Knowledge](https://help.offsec.com/hc/en-us/articles/38543335188756-OSCP-Body-of-knowledge)
- [Current OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)

[← Python Port](045%20-%20Python%20Port%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [SNMP MiB →](047%20-%20SNMP%20MiB%20%E2%80%94%20OSCP%20Study%20Summary.md)
