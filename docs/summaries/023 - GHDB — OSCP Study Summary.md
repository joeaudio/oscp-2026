---
title: "GHDB — OSCP Study Summary"
clip: pwk-023
tags:
  - oscp/pwk-video
  - oscp/ghdb
---
# GHDB — OSCP Study Summary

[← Google Hacking](022%20-%20Google%20Hacking%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Active information gathering →](024%20-%20Active%20information%20gathering%20%E2%80%94%20scope%20and%20progression.md)

**Search tags:** #oscp/clip/pwk-023 #oscp/bok/information-gathering/passive #oscp/ghdb

## Contents

- [Summary](#summary)
- [Interpretation](#interpretation)
- [Exam workflow](#exam-workflow)
- [Commands](#commands)
- [References](#references)

## Summary

- Use GHDB categories to choose a search pattern for a concrete recon question, then constrain it to an authorized domain and validate the original result.
- Prioritize queries that match observed technologies or names; an indexed result is only a lead. Open the original page, confirm it belongs to the in-scope organization, and record the exact URL and evidence.
- Use GHDB alongside other public sources such as search engines, social networks, directory listings, and specialist services; avoid broad searches that produce unmanageable noise.

## Interpretation

- GHDB organizes search patterns into categories such as footholds, username files, sensitive directories, and web-server detection. Choose a category from a concrete recon question rather than browsing randomly.
- Add an exact domain constraint to keep results focused. A search-engine hit can be stale, misattributed, or removed; verify the original page and ownership before reporting it.
- Record the query, search engine, result URL, access time, and what the page actually exposed. Do not download, access, or test sensitive material beyond the assessment's authorization.

## Exam workflow

1. **Start from an in-scope domain and a question.** For example, search for publicly indexed PDF files on `example.com` using `site:example.com filetype:pdf`.
2. **Use GHDB to refine the pattern.** Open the [Exploit-DB GHDB](https://www.exploit-db.com/google-hacking-database), choose a category tied to the question, inspect an entry, then adapt it with the exact authorized domain filter.
3. **Validate each result.** Open the result's original URL; check the hostname, page content, and whether the information is actually public and relevant. Search results alone are not proof.
4. **Record and move on.** Save the query, source URL, result URL, timestamp, and finding. Use a relevant username, technology, or exposed-document clue to choose the next scoped enumeration step.

## Commands
**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

Search-engine queries are not shell commands. These are illustrative, domain-scoped queries; only the categories are shown in the clip.

```text
site:example.com filetype:pdf
site:example.com ("password" OR "username")
site:example.com intitle:index.of
```

Replace `example.com` with an authorized domain. Use one focused query at a time; verify each result at its original URL and avoid collecting unrelated personal or sensitive data. GHDB contains many patterns—adapt only the one relevant to an observed lead.


## References

- [Exploit-DB Google Hacking Database](https://www.exploit-db.com/google-hacking-database)
- [OffSec OSCP+ Body of Knowledge](https://help.offsec.com/hc/en-us/articles/38543335188756-OSCP-Body-of-knowledge)
- [Current OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)

[← Google Hacking](022%20-%20Google%20Hacking%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Active information gathering →](024%20-%20Active%20information%20gathering%20%E2%80%94%20scope%20and%20progression.md)
