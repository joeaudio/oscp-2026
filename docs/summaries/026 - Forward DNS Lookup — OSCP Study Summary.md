---
title: "Forward DNS Lookup — OSCP Study Summary"
clip: pwk-026
tags:
  - oscp/pwk-video
  - oscp/forward-dns-lookup
---
# Forward DNS Lookup — OSCP Study Summary

[← DNS Enumeration](025%20-%20DNS%20Enumeration%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Reverse DNS Lookup →](027%20-%20Reverse%20DNS%20Lookup%20%E2%80%94%20OSCP%20Study%20Summary.md)

**Search tags:** #oscp/clip/pwk-026 #oscp/bok/information-gathering/active #oscp/forward-dns-lookup

## Contents

- [Summary](#summary)
- [Interpretation](#interpretation)
- [Exam workflow](#exam-workflow)
- [Commands](#commands)
- [References](#references)

## Summary

- The course script loops through a short hostname list, appends each label to the domain, runs `host`, and filters positive address answers to print the FQDN and IPv4 address.
- The wordlist is a set of guesses, not a discovered asset list. Keep it short and tied to the engagement; a positive DNS answer identifies a name/address pair at query time.
- `host` plus `grep`/field extraction is output-format dependent. Validate candidates and do not treat unresolved names as proof they do not exist.
- A resolved name suggests a next service check, but does not establish that the named service is listening or that the IP is in scope.

## Interpretation

- `host name.example.com` makes one forward lookup. The clip filters for `has address` and selects the FQDN and IPv4 fields.
- A short hostname list limits query volume and makes results reviewable. Avoid substituting a large wordlist or broad automated enumeration without explicit authorization.
- The course loop searches A-record-style output; it can miss IPv6, CNAMEs, or records whose output does not contain `has address`.

## Exam workflow

1. **Create a small candidate list** for the authorized domain:

   ```bash
   printf '%s\n' www ftp mail owa proxy router admin > hosts.txt
   ```

These are example labels from the course list; use only candidates relevant to the scoped organization.

2. **Run a forward lookup for each label** with the script in Commands:

   ```bash
   bash forward.sh example.com hosts.txt
   ```

Replace `example.com` with the in-scope domain. The script prints only positive address answers. Review every returned FQDN and address.

3. **Record positive and negative results.** A positive answer becomes a scoped lead; a missing line means only that the query produced no matching output.

4. **Choose the next step:** correlate with forward/reverse records, then enumerate a service only after confirming the address is in scope.

## Commands
**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

The source uses `list.txt`, `host`, `grep`, and `cut`; the script below keeps the same small-list workflow while quoting inputs and accepting the domain as an argument. It is a normalized learning example, not a verbatim copy.

### Candidate labels

```bash
printf '%s\n' www ftp mail owa proxy router admin > hosts.txt
```

### `forward.sh`

```bash
#!/usr/bin/env bash
set -u
domain=${1:?Usage: bash forward.sh domain [names-file]}
names_file=${2:-hosts.txt}
while IFS= read -r label; do
  [[ -z "$label" ]] && continue
  host "${label}.${domain}" | awk '/ has address / { print $1, $4 }'
done < "$names_file"
```

`while IFS= read -r` reads each line without splitting; `awk` prints the queried FQDN and returned IPv4 address. This depends on the `host` output format, as in the source.

### Run the lookup

```bash
bash forward.sh example.com hosts.txt
```

Replace the domain with an authorized domain. `bash forward.sh` runs the script without needing executable permissions; the source instead uses `chmod 755 forward.sh` followed by `./forward.sh`.


## References

- [OffSec OSCP+ BOK](https://help.offsec.com/hc/en-us/articles/38543335188756-OSCP-Body-of-knowledge)
- [host(1) manual](https://manpages.debian.org/bookworm/bind9-host/host.1.en.html)
- [Current OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)

[← DNS Enumeration](025%20-%20DNS%20Enumeration%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Reverse DNS Lookup →](027%20-%20Reverse%20DNS%20Lookup%20%E2%80%94%20OSCP%20Study%20Summary.md)
