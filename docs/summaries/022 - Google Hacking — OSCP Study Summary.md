---
title: "Google Hacking — OSCP Study Summary"
clip: pwk-022
tags:
  - oscp/pwk-video
  - oscp/google-hacking
---
# Google Hacking — OSCP Study Summary

[← Google Search](021%20-%20Google%20Search%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [GHDB →](023%20-%20GHDB%20%E2%80%94%20OSCP%20Study%20Summary.md)

**Search tags:** #oscp/clip/pwk-022 #oscp/bok/information-gathering/passive #oscp/google-hacking

## Contents

- [Summary](#summary)
- [Interpretation](#interpretation)
- [Exam workflow](#exam-workflow)
- [Commands](#commands)
- [References](#references)

## Summary

- Search for known page-title (`intitle:`) and URL-path (`inurl:`) signatures, constrained to an authorized domain, to identify indexed services or files for minimal verification. A search result alone does not prove live exposure or authorize access.

## Interpretation

- Search operators can surface indexed device pages or exposed files when a distinctive title or URL path is known. Restrict every query to the authorized domain; do not search globally for exposed devices.
- `intitle:` matches page-title text and `inurl:` matches URL-path text. Results may be stale, misclassified, or third-party pages; they are leads, not proof of live exposure.
- A result for an administration interface, database panel, or backdoor signature does not authorize login, modification, or exploitation. Validate minimally within scope and document the source URL.
- Multiple operators can narrow a query, for example a domain filter plus a title or path signature. Avoid opening or downloading sensitive content beyond the engagement authorization.

## Exam workflow

1. **Confirm the in-scope domain**, then select one signature tied to an observed technology or question.
2. **Search within that domain.** For example, use `site:example.com intitle:"VNC Viewer for Java"` to find indexed pages with that title, or `site:example.com inurl:control/userimage.html` to look for the path pattern discussed in the clip.
3. **Validate the hit without assuming exposure.** Confirm the hostname and page title/path at the original URL; note stale results, redirects, and third-party hosting.
4. **Stop at the authorized validation boundary.** Do not authenticate, alter data, or exploit a result unless the written scope explicitly permits it. Record the query, URL, timestamp, and minimal evidence.
5. **Use the verified lead for the next scoped step.** A confirmed in-scope service may warrant ordinary service enumeration; a search hit alone does not.

## Commands
**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

These are search-engine queries, not shell commands. They adapt the clip's `intitle:` and `inurl:` examples to a domain filter; replace `example.com` only with an authorized domain.

```text
site:example.com intitle:"VNC Viewer for Java"
site:example.com inurl:control/userimage.html
site:example.com intitle:phpMyAdmin
```

Use a result only as a lead. Verify the original URL and follow the written scope; do not attempt default credentials or access/change exposed data based only on a search hit.


## References

- [OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)
- [OffSec OSCP+ Body of Knowledge](https://help.offsec.com/hc/en-us/articles/38543335188756-OSCP-Body-of-knowledge)
- [Current OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)

[← Google Search](021%20-%20Google%20Search%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [GHDB →](023%20-%20GHDB%20%E2%80%94%20OSCP%20Study%20Summary.md)
