---
title: "DNS Enumeration — OSCP Study Summary"
clip: pwk-025
tags:
  - oscp/pwk-video
  - oscp/dns-enumeration
---
# DNS Enumeration — OSCP Study Summary

[← Active information gathering](024%20-%20Active%20information%20gathering%20%E2%80%94%20scope%20and%20progression.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Forward DNS Lookup →](026%20-%20Forward%20DNS%20Lookup%20%E2%80%94%20OSCP%20Study%20Summary.md)

**Search tags:** #oscp/clip/pwk-025 #oscp/bok/information-gathering/active #oscp/dns-enumeration

## Contents

- [Summary](#summary)
- [Interpretation](#interpretation)
- [Exam workflow](#exam-workflow)
- [Commands](#commands)
- [References](#references)

## Summary

- Query the lab domain for NS records, MX records and priorities, and candidate host addresses; compare positive `has address` output with a failed candidate lookup. Run the same sequence only for an authorized domain.
- NS answers identify advertised name servers; MX answers identify mail exchangers and priorities; A/AAAA answers map a hostname to an address.
- A positive `has address` result proves only that DNS returned an address at query time. A failed lookup is not proof that every possible hostname is absent.
- The course lab domain and address are historical examples. Replace them with explicitly authorized assessment data before any direct service checks.

## Interpretation

- `host -t ns` asks for NS records; `host -t mx` asks for MX records, whose lower preference value is tried first by mail delivery.
- `host www.example.com` tests one candidate name. A returned address is DNS evidence, not proof that the host is reachable or in scope.
- A failed candidate can mean no record, a negative response, or resolver behavior. Record the exact result and resolver/time rather than treating it as a complete hostname search.

## Exam workflow

1. **Set the authorized domain** and query its name servers:

   ```bash
   host -t ns example.com
   ```

Replace `example.com` with the in-scope domain. Record returned NS names; they identify advertised DNS servers, not necessarily every DNS host in the organization.

2. **Query mail exchangers and priorities:**

   ```bash
   host -t mx example.com
   ```

Lower MX preference values are tried before higher values. Record all answers and use the names only as scoped leads.

3. **Test a specific candidate hostname:**

   ```bash
   host www.example.com
   ```

`has address` indicates a positive IPv4 response; compare the result with scope before active probing.

4. **Check one deliberately invalid candidate** only to understand failure output, not as a test of completeness:

   ```bash
   host nonexistent-hostname.example.com
   ```

A negative result applies only to that name/query. Use a small, justified candidate list for follow-up and preserve the DNS output.

## Commands
**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

The course demonstrates these four queries on `megacorpone.com`; use the documentation domain below as a copyable pattern and substitute only authorized assessment data.

### Name servers

```bash
host -t ns example.com
```

### Mail exchangers

```bash
host -t mx example.com
```

### Candidate address lookup

```bash
host www.example.com
```

`has address` shows a DNS address response. It does not show an open service.

### Negative candidate example

```bash
host nonexistent-hostname.example.com
```

This tests only that name. A negative answer does not establish that no other names exist.


## References

- [OffSec OSCP+ BOK](https://help.offsec.com/hc/en-us/articles/38543335188756-OSCP-Body-of-knowledge)
- [host(1) manual](https://manpages.debian.org/bookworm/bind9-host/host.1.en.html)
- [Current OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)

[← Active information gathering](024%20-%20Active%20information%20gathering%20%E2%80%94%20scope%20and%20progression.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Forward DNS Lookup →](026%20-%20Forward%20DNS%20Lookup%20%E2%80%94%20OSCP%20Study%20Summary.md)
