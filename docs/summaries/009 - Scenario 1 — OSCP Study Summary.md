---
title: "Scenario 1 — OSCP Study Summary"
clip: pwk-009
tags:
  - oscp/pwk-video
  - oscp/scenario-1
---
# Scenario 1 — OSCP Study Summary

[← Bash Shell](008%20-%20Bash%20Shell%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Scenario 2 →](010%20-%20Scenario%202%20%E2%80%94%20OSCP%20Study%20Summary.md)

**Search tags:** #oscp/clip/pwk-009 #oscp/scenario-1

## Contents

- [Summary](#summary)
- [Interpretation](#interpretation)
- [Exam workflow](#exam-workflow)
- [Commands](#commands)
- [References](#references)

## Summary

- The lesson demonstrates a repeatable text-processing chain: download an authorized page, extract candidate hostnames, filter to the target domain, remove duplicates, save the reviewed list, then resolve each name with `host`. Returned IP addresses are leads for scoped service enumeration, not proof that a host is reachable.
- Do not treat a regex scrape as a complete HTML parser; the lesson itself observes missed links.
- DNS can return multiple addresses or change over time; record the query and timestamp if the result matters.
- A resolved name is a lead. Confirm it is in scope, then use the authorized enumeration workflow to check reachable services.

## Interpretation

- Do not treat a regex scrape as a complete HTML parser; the lesson itself observes missed links.
- DNS can return multiple addresses or change over time; record the query and timestamp if the result matters.
- A resolved name is a lead. Confirm it is in scope, then use the authorized enumeration workflow to check reachable services.
- No exact Hacker Blueprint machine or IppSec video match was verified for this general shell-text-processing example.

## Exam workflow

1. **Save a known, authorized page for analysis:**

   ```bash
   wget -O index.html https://www.example.com/
   ```

Replace the URL with a page and domain explicitly in scope. `-O` names the saved file; inspect it before extracting names.

2. **Extract candidate subdomains and remove duplicates:**

   ```bash
   grep -oE '([[:alnum:]-]+\.)*example\.com' index.html | sort -u > hosts.txt
   cat hosts.txt
   ```

Replace `example.com` with the authorized domain. `grep -oE` prints regex matches, `sort -u` deduplicates them, and the `cat` check lets you catch unrelated or malformed names before DNS queries. This parser can miss names or match unrelated text; it is not a complete HTML parser.

3. **Resolve each reviewed hostname:**

   ```bash
   while IFS= read -r name; do host "$name"; done < hosts.txt
   ```

Each `host` response is a DNS answer at query time. Record A/AAAA answers and continue only with names confirmed in scope; a DNS answer does not prove an IP is reachable or an associated service is open.

4. **Use the result to select the next scoped check.** Confirm the address and hostname relationship, then follow the relevant service-enumeration workflow; do not turn a passive name list into an unbounded scan.

## Commands
**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

The transcript's individual `grep`, `cut`, `sort -u`, `grep -o`, `wget`, and `host` references are assembled here into a followable example. The regex is a supplemental normalized alternative; the page extraction is brittle and each candidate needs review.

### Download an in-scope page

```bash
wget -O index.html https://www.example.com/
```

### Extract and review candidate names

```bash
grep -oE '([[:alnum:]-]+\.)*example\.com' index.html | sort -u > hosts.txt
cat hosts.txt
```

### Resolve reviewed names

```bash
while IFS= read -r name; do host "$name"; done < hosts.txt
```

The loop reads one hostname per line without splitting spaces and queries DNS. Review `hosts.txt` first; only use names within the authorized scope. DNS answers can change and may contain multiple records.

For a real assessment, the current scope and exam guide take precedence over the historical Cisco.com course example. The regex pipeline is a learning aid, not a complete HTML parser or a claim that this workflow is an exam requirement.


## References

- [OffSec OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)
- [Current OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)

[← Bash Shell](008%20-%20Bash%20Shell%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Scenario 2 →](010%20-%20Scenario%202%20%E2%80%94%20OSCP%20Study%20Summary.md)
