---
title: "Zone Transfers — OSCP Study Summary"
clip: pwk-028
tags:
  - oscp/pwk-video
  - oscp/zone-transfers
---
# Zone Transfers — OSCP Study Summary

[← Reverse DNS Lookup](027%20-%20Reverse%20DNS%20Lookup%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Port Scanning →](029%20-%20Port%20Scanning%20%E2%80%94%20OSCP%20Study%20Summary.md)

**Search tags:** #oscp/clip/pwk-028 #oscp/bok/information-gathering/active #oscp/zone-transfers

## Contents

- [Summary](#summary)
- [Interpretation](#interpretation)
- [Exam workflow](#exam-workflow)
- [Commands](#commands)
- [References](#references)

## Summary

- Query NS records, then run `host -l DOMAIN SERVER` against each listed server; the course's first server refuses while the second returns the zone records. Save full output and validate every record against scope.
- A successful AXFR returns configured DNS records and can expose hostnames/IP mappings; it is an information-disclosure finding, not proof that listed services are reachable or vulnerable.
- Test only name servers and domains in the written scope. A refusal from one server does not predict the response from another.
- The video also automates the test across advertised NS records; inspect and understand a script before running it.

## Interpretation

- `host -t ns` lists advertised name servers; `host -l DOMAIN SERVER` requests an AXFR from one specific server.
- `NOTAUTH` from `ns1` means that server did not authorize the transfer; the successful `ns2` response shows zone data was disclosed by that server at that time.
- The source script filters for `has address`, so it hides other record types and failure details. Inspect full `host -l` output when interpreting a result.
- A zone listing is only a set of DNS records. Confirm domain ownership and scope before probing any returned address.

## Exam workflow

1. **List name servers for the authorized domain:**

   ```bash
   host -t ns example.com
   ```

Replace `example.com` with an in-scope domain. Record each returned NS name.

2. **Try AXFR against each listed server individually:**

   ```bash
   host -l example.com ns1.example.com
   host -l example.com ns2.example.com
   ```

Replace both names with the authorized zone and its actual NS records. `-l` requests the zone listing; one server's refusal does not establish the result for the others.

3. **Interpret the response.** A successful listing exposes DNS records; `NOTAUTH`, refusal, or timeout means that attempt did not return a zone. Save the complete output and server queried.

4. **If the domain has several authorized name servers,** use the lab script below to test them sequentially. Review the script and its output filter before execution.

5. **Validate disclosed records against scope** before any active service check. Do not treat AXFR success as a breach or as proof a host is live.

## Commands
**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

The source directly demonstrates `host -t ns`, `host -l`, and a Bash loop. The script below is a safer, normalized equivalent: it accepts one domain, preserves full AXFR diagnostics, and avoids filtering away record types.

### Discover name servers

```bash
host -t ns example.com
```

### Test one server

```bash
host -l example.com ns1.example.com
```

`-l` requests a zone listing from the named server. Replace the domain and NS with values confirmed in scope.

### Test every advertised server (`axfr.sh`)

```bash
#!/usr/bin/env bash
set -u
domain=${1:?Usage: bash axfr.sh domain}
while IFS= read -r server; do
  printf '\n[*] AXFR %s via %s\n' "$domain" "$server"
  host -l "$domain" "$server"
done < <(host -t ns "$domain" | awk '/name server/ { print $NF }')
```

`awk` extracts the last field (the NS name) from standard `host -t ns` output. The process-substitution loop keeps each server as one value. Unlike the source's `grep "has address"`, this preserves both failed-transfer diagnostics and all returned record types.

Run only after confirming the domain is in scope:

```bash
bash axfr.sh example.com
```

The documentation domain is a placeholder; substitute the authorized assessment domain.


## References

- [OffSec BOK](https://help.offsec.com/hc/en-us/articles/38543335188756-OSCP-Body-of-knowledge)
- [host(1) manual](https://manpages.debian.org/bookworm/bind9-host/host.1.en.html)
- [Current OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)

[← Reverse DNS Lookup](027%20-%20Reverse%20DNS%20Lookup%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Port Scanning →](029%20-%20Port%20Scanning%20%E2%80%94%20OSCP%20Study%20Summary.md)
