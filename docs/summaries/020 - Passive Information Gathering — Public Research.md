---
title: "Passive Information Gathering — Public Research"
clip: pwk-020
tags:
  - oscp/pwk-video
  - oscp/passive-information-gathering
---
# Passive Information Gathering — Public Research

[← Wireshark](019%20-%20Wireshark%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Google Search →](021%20-%20Google%20Search%20%E2%80%94%20OSCP%20Study%20Summary.md)

**Search tags:** #oscp/clip/pwk-020 #oscp/bok/information-gathering/passive #oscp/passive-information-gathering

## Contents

- [Summary](#summary)
- [Interpretation](#interpretation)
- [Exam workflow](#exam-workflow)
- [Commands](#commands)
- [References](#references)

## Summary

- Begin information gathering with public sources—search results, company information, and the organization's published site—to identify useful context such as business activities, contact details, and login portals. Record leads and confirm scope before active testing.

## Interpretation

- Separate passive collection from direct interaction. Search engines, public registries, and public company material can reveal context without sending probes to the target; visiting the target's own website makes a normal web request but is not vulnerability scanning.
- Start from a specific question—what the organization does, which public domains it uses, or where a login portal is published—rather than collecting every available detail.
- Treat contact details, login pages, technology clues, and third-party mentions as leads. Confirm domain ownership and assessment scope before active enumeration.
- Website design or source quality is not reliable evidence of security budget or security posture; use technical evidence for those conclusions.

## Exam workflow

1. **Write down the authorized organization, domains, and exclusions.** Do not infer that every brand, subsidiary, or linked host is in scope.
2. **Collect public context:** review the organization's public site, contact/about pages, public company sources, and search results. Note public names, email patterns, portals, and technology clues without testing credentials or exploiting content.
3. **Corroborate each lead** with a second public source and record the source URL, observation, and time. A search result may be stale or refer to a third party.
4. **Prioritize leads for the next phase.** Map confirmed in-scope domains and relevant services, then begin active enumeration only under the engagement scope and rules.

## Commands
**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

The clip describes a research phase, not a terminal procedure. These are illustrative search-engine queries; replace `example.com` with an in-scope organization domain and verify results at the original source.

```text
site:example.com
site:example.com (about OR contact OR careers)
site:example.com inurl:login
```

Use each query to answer one question. A result is a lead, not proof that the referenced host belongs to the authorized target or is in scope.


## References

- [OffSec OSCP+ Body of Knowledge](https://help.offsec.com/hc/en-us/articles/38543335188756-OSCP-Body-of-knowledge)
- [OffSec OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)

[← Wireshark](019%20-%20Wireshark%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Google Search →](021%20-%20Google%20Search%20%E2%80%94%20OSCP%20Study%20Summary.md)
