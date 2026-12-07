---
title: "OpenVAS — OSCP Study Summary"
clip: pwk-051
tags:
  - oscp/pwk-video
  - oscp/openvas
---
# OpenVAS — OSCP Study Summary

[← More NSE Scripts](050%20-%20More%20NSE%20Scripts%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Buffer Overflows →](052%20-%20Buffer%20Overflows%20%E2%80%94%20Stack%20Memory%20and%20Input%20Corruption.md)

**Search tags:** #oscp/clip/pwk-051 #oscp/bok/vulnerability-scanning #oscp/openvas

## Contents

- [Summary](#summary)
- [Interpretation](#interpretation)
- [Exam workflow](#exam-workflow)
- [Commands](#commands)
- [References](#references)

## Summary

- The lab initializes OpenVAS, starts its services, scans selected hosts through `https://127.0.0.1:9392`, and reviews a report with seven high findings plus medium/low results. Treat those as scanner leads and verify service, version, and conditions independently.
- The clip’s report shows seven high findings plus medium/low findings; those are historical scanner results for its lab hosts, not findings to transfer to another target.
- **OpenVAS/Greenbone is prohibited in the current OSCP exam as a mass vulnerability scanner.** Use the video only to learn scanner limitations; do not launch it during the exam.

## Interpretation

- A scan report can contain false positives, findings that are technically present but not exploitable, and false negatives. Check evidence manually rather than relying on severity ranking.
- In a permitted lab, use scan configuration and target scope deliberately; broad automated checks can create load and produce findings that consume time to triage.
- For OSCP exam work, OpenVAS and other mass vulnerability scanners are prohibited. Build a host/service picture with permitted tools, then verify specific vulnerabilities manually.

## Exam workflow

1. **Exam boundary:** do not start OpenVAS/Greenbone during the OSCP exam; the current Exam Guide prohibits mass vulnerability scanners.
2. In an authorized training lab only, the historical video initializes OpenVAS, starts its services on later runs, and uses its local HTTPS interface on port 9392 to configure a scoped scan.
3. Review each report entry, not just severity: identify the affected host/service, claimed version/patch condition, and evidence supporting the finding.
4. Confirm a candidate with a permitted, focused manual check. Mark unsupported or conflicting claims unverified; scanners can both miss real issues and report false ones.
5. Use validated service evidence to select the next enumeration or exploitation step; do not treat an automated report as proof.

## Commands
**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

**Exam rule: do not run these commands during the OSCP exam.** The names below are the 2013 Kali lab commands shown in the video; they are historical and may not exist on current Kali. OpenVAS/Greenbone mass scanning is prohibited by the current Exam Guide.

```bash
openvas-setup
openvas-start
```

The video’s local management interface was `https://127.0.0.1:9392`. For allowed exam enumeration, use service-specific checks and manually validate any candidate finding.


## References

- [“Understand the considerations of a Vulnerability Scan” and “Learn about the different types of Vulnerability Scans”](https://help.offsec.com/hc/en-us/articles/38543335188756-OSCP-Body-of-knowledge)
- [OffSec OSCP+ Body of Knowledge](https://help.offsec.com/hc/en-us/articles/38543335188756-OSCP-Body-of-knowledge)
- [OSCP Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)
- [Current OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)

[← More NSE Scripts](050%20-%20More%20NSE%20Scripts%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Buffer Overflows →](052%20-%20Buffer%20Overflows%20%E2%80%94%20Stack%20Memory%20and%20Input%20Corruption.md)
