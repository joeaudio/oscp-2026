---
title: "SNMP MiB — OSCP Study Summary"
clip: pwk-047
tags:
  - oscp/pwk-video
  - oscp/snmp-mib
---
# SNMP MiB — OSCP Study Summary

[← SNMP Enumeration](046%20-%20SNMP%20Enumeration%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [SNMPWalk →](048%20-%20SNMPWalk%20%E2%80%94%20OSCP%20Study%20Summary.md)

**Search tags:** #oscp/clip/pwk-047 #oscp/bok/information-gathering/active #oscp/snmp-mib

## Contents

- [Summary](#summary)
- [Interpretation](#interpretation)
- [Exam workflow](#exam-workflow)
- [Commands](#commands)
- [References](#references)

## Summary

- The clip scans UDP/161, checks target IPs against a supplied community-string list with `onesixtyone -c ... -i ...`, then proceeds to relevant MIB queries. Keep all targets and candidates explicitly authorized.
- A MIB is an OID tree: query the branch that answers a host-enumeration question instead of dumping the full tree. The clip’s useful Windows branches include running programs (`192.0.2.1.192.0.2.3.2.1.2`), software (`192.0.2.1.192.0.2.4.3.1.2`), users (`192.0.2.1.192.0.2.6.2.25`), and TCP local ports (`192.0.2.1.192.0.2.2.1.3`).
- A community-string response proves that the tested service accepted that string for the query; it is not an OS login or proof of write access. Continue with focused OID queries in [PWK 48 — SNMPWalk](048%20-%20SNMPWalk%20—%20OSCP%20Study%20Summary.md).

## Interpretation

- Stage the work: identify the in-scope host → scan UDP/161 → validate an SNMP response/community → query only relevant OID branches → record useful host details.
- `open|filtered` means Nmap could not distinguish a listening UDP service from packet filtering. Silence is not a confirmed open port; use a protocol-aware follow-up.
- The course community-string checker tests only its supplied candidates. Use candidate values only when authorized, and treat a match as read-access evidence for that service—not as credentials for other protocols.
- Process names, software/hotfixes, user names, and local ports can direct later enumeration. Corroborate sensitive leads and retain the exact OID/value pair.

## Exam workflow

1. Scan only the authorized host for UDP/161 and save the result:

   ```bash
   sudo nmap -n -sU --open -p 161 -oN scans/snmp-161.txt 192.0.2.30
   ```

`open|filtered` remains inconclusive; do not report it as confirmed SNMP.
2. If you have a known, authorized read community, validate it with a focused `snmpwalk` query (see [PWK 48 — SNMPWalk](048%20-%20SNMPWalk%20—%20OSCP%20Study%20Summary.md)). If using `onesixtyone`, keep the candidate file and target list limited to explicitly authorized values/hosts.
3. Query only the OID branch related to your question, such as processes, installed software, users, or TCP ports. Save the command, OID, and returned values.
4. Use the resulting host details to choose a focused next enumeration step; do not infer exploitation or write permission from SNMP read output.

## Commands
**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

Start with the source’s bounded UDP scan. Replace the documentation IP with a single authorized target; retain `open|filtered` as an uncertain result.

```bash
sudo nmap -n -sU --open -p 161 -oN scans/snmp-161.txt 192.0.2.30
```

The clip uses a community-string list and IP list with `onesixtyone`. This is a bounded course-lab example; the tool is not named in the Exam Guide. Keep the files to authorized input only:

```bash
printf 'public\n' > community.txt
printf '192.0.2.30\n' > targets.txt
onesixtyone -c community.txt -i targets.txt
```

Use `public` only if it is an explicitly authorized lab candidate; do not treat it as a default credential to try broadly. For actual MIB queries, continue to [PWK 48 — SNMPWalk](048%20-%20SNMPWalk%20—%20OSCP%20Study%20Summary.md).


## References

- [BOK](https://help.offsec.com/hc/en-us/articles/38543335188756-OSCP-Body-of-knowledge)
- [Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)
- [Nmap UDP scan guide](https://nmap.org/book/scan-methods-udp-scan.html)
- [OffSec OSCP+ Body of Knowledge](https://help.offsec.com/hc/en-us/articles/38543335188756-OSCP-Body-of-knowledge)
- [Current OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)

[← SNMP Enumeration](046%20-%20SNMP%20Enumeration%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [SNMPWalk →](048%20-%20SNMPWalk%20%E2%80%94%20OSCP%20Study%20Summary.md)
