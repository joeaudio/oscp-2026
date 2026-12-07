---
title: "Reverse DNS Lookup — OSCP Study Summary"
clip: pwk-027
tags:
  - oscp/pwk-video
  - oscp/reverse-dns-lookup
---
# Reverse DNS Lookup — OSCP Study Summary

[← Forward DNS Lookup](026%20-%20Forward%20DNS%20Lookup%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Zone Transfers →](028%20-%20Zone%20Transfers%20%E2%80%94%20OSCP%20Study%20Summary.md)

**Search tags:** #oscp/clip/pwk-027 #oscp/bok/information-gathering/active #oscp/reverse-dns-lookup

## Contents

- [Summary](#summary)
- [Interpretation](#interpretation)
- [Exam workflow](#exam-workflow)
- [Commands](#commands)
- [References](#references)

## Summary

- The lab reverse-resolves a bounded `.72`–`.91` range with `host`, filters returned names for the organization, and uses PTR results to expand its network map. Keep a real assessment range explicitly in scope.
- Reverse DNS can reveal names not found by a short forward-lookup list, but PTR records are optional and can be stale or misleading.
- A PTR answer is a hostname claim, not proof of current ownership, reachability, or service purpose. Compare it with forward DNS and the written scope.
- Keep the range narrow and tied to addresses already confirmed in scope; the clip deliberately checks only a bounded final-octet range.

## Interpretation

- `host <IP>` performs a reverse lookup and reports a PTR name when one exists. No PTR response does not mean the address is unused.
- The source filters names containing `megacorp` and selects text fields; that can hide valid records for other names and relies on `host` formatting.
- Returned PTR names suggest labels or functions (for example, `vpn` or `mail`) but do not prove those services are running.

## Exam workflow

1. **Choose a bounded address range already confirmed in scope.** The course tests `.72` through `.91`; do not reuse its historical public network.
2. **Query PTR records for those addresses:**

   ```bash
   for last in $(seq 72 91); do host "192.0.2.$last"; done
   ```

Replace `192.0.2` and the bounds with an authorized range. `host` performs the reverse lookup; review any `pointer` answers.

3. **Compare each PTR name with forward DNS** using `host name.example.com`. A matching forward address strengthens the mapping; it still does not prove service reachability.

4. **Record confirmed names and choose focused service checks** only for addresses and names within scope. Preserve the query range, resolver answers, and time.

## Commands
**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

The source sweeps only 20 addresses. This normalized loop removes the course's organization-name filter so that unrelated PTR names are not silently discarded; use only a bounded in-scope range.

### Query the course-sized range (documentation network)

```bash
for last in $(seq 72 91); do
  host "192.0.2.$last"
done
```

Replace `192.0.2` and the range with confirmed in-scope addresses. `seq 72 91` generates 20 final octets; the quoted address is passed as one argument to `host`.

### Keep only PTR answer lines

```bash
for last in $(seq 72 91); do
  host "192.0.2.$last" | awk '/domain name pointer/ { print $1, $5 }'
done
```

The filter prints the reverse-query name and PTR hostname for standard `host` output. Review unfiltered output if the format differs; do not filter only for one expected organization string.

### Check a PTR name forward

```bash
host www.example.com
```

Compare the resulting address with the original in-scope IP. A match supports the relationship but does not prove ownership or a live service.


## References

- [OffSec BOK](https://help.offsec.com/hc/en-us/articles/38543335188756-OSCP-Body-of-knowledge)
- [host(1) manual](https://manpages.debian.org/bookworm/bind9-host/host.1.en.html)
- [Current OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)

[← Forward DNS Lookup](026%20-%20Forward%20DNS%20Lookup%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Zone Transfers →](028%20-%20Zone%20Transfers%20%E2%80%94%20OSCP%20Study%20Summary.md)
