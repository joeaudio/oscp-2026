---
title: "Google Search — OSCP Study Summary"
clip: pwk-021
tags:
  - oscp/pwk-video
  - oscp/google-search
---
# Google Search — OSCP Study Summary

[← Passive Information Gathering](020%20-%20Passive%20Information%20Gathering%20%E2%80%94%20Public%20Research.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Google Hacking →](022%20-%20Google%20Hacking%20%E2%80%94%20OSCP%20Study%20Summary.md)

**Search tags:** #oscp/clip/pwk-021 #oscp/bok/information-gathering/passive #oscp/google-search

## Contents

- [Summary](#summary)
- [Interpretation](#interpretation)
- [Exam workflow](#exam-workflow)
- [Commands](#commands)
- [References](#references)

## Summary

- Use `site:` to constrain indexed results, `-site:` to reduce primary-host noise, and `filetype:pptx` plus an exact phrase to locate relevant public presentations. Treat result URLs as leads and verify them at the original source.

## Interpretation

- `site:example.com` narrows indexed pages to the domain and its subdomains, but results mix hostnames with ordinary pages on the primary website.
- Add `-site:www.example.com` to reduce main-site noise when looking for other indexed subdomains; search-engine indexing is incomplete and is not a subdomain inventory.
- `filetype:pptx` narrows results to indexed PowerPoint files. Add a phrase such as `"penetration testing"` only when it answers a scoped question; open and verify the original document URL.
- Result counts are approximate and change over time. They do not reliably measure organization size or prove that all returned pages are accessible now.

## Exam workflow

1. **Confirm the authorized domain.** Replace `example.com` below only with a domain in scope.
2. **Map indexed pages and reduce primary-site noise:** search for `site:example.com`, then `site:example.com -site:www.example.com`. Compare hostnames in result URLs; do not assume every result represents a separate subdomain.
3. **Search for a specific public document type only when relevant:** use `site:example.com filetype:pptx "penetration testing"`. Verify the original URL, publication context, and relevance without downloading unrelated sensitive data.
4. **Record search terms, engine, result URL, and time.** Use a verified in-scope hostname as a lead for the next scoped enumeration phase; do not scan a search result based only on indexing.

## Commands
**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

These are search-engine queries, not shell commands. They adapt the operators demonstrated in the clip to a documentation domain; use only an authorized domain and validate each result.

```text
site:example.com
site:example.com -site:www.example.com
site:example.com filetype:pptx "penetration testing"
```

The first query finds indexed domain results, the second suppresses the primary `www` host, and the third looks for matching PowerPoint files. Search results can be stale and are not a complete asset list.


## References

- [OffSec OSCP+ Body of Knowledge](https://help.offsec.com/hc/en-us/articles/38543335188756-OSCP-Body-of-knowledge)
- [Current OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)

[← Passive Information Gathering](020%20-%20Passive%20Information%20Gathering%20%E2%80%94%20Public%20Research.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Google Hacking →](022%20-%20Google%20Hacking%20%E2%80%94%20OSCP%20Study%20Summary.md)
