---
title: "VRFY Script — OSCP Study Summary"
clip: pwk-044
tags:
  - oscp/pwk-video
  - oscp/vrfy-script
---
# VRFY Script — OSCP Study Summary

[← SMTP Enumeration](043%20-%20SMTP%20Enumeration%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Python Port →](045%20-%20Python%20Port%20%E2%80%94%20OSCP%20Study%20Summary.md)

**Search tags:** #oscp/clip/pwk-044 #oscp/bok/information-gathering/active #oscp/vrfy-script

## Contents

- [Summary](#summary)
- [Interpretation](#interpretation)
- [Exam workflow](#exam-workflow)
- [Commands](#commands)
- [References](#references)

## Summary

- The clip reads candidate names from `users.txt`, sends one `VRFY name` request per TCP connection to port 25, suppresses connection errors, and filters replies beginning with `250`. Use only a small, authorized candidate list and compare full responses with a known negative.
- The lesson filters replies beginning with `250`; this identifies positive responses from that server, not valid credentials. Keep response text and compare it with a controlled nonexistent name before treating it as account disclosure.
- The Bash loop is a quick lab helper. Bound each connection with a timeout, preserve evidence, and stop if the server rate-limits or the assessment rules prohibit automated enumeration.

## Interpretation

- A `250` response indicates that the server accepted that `VRFY` request; compare the full reply with the known-negative response from PWK 43. SMTP implementations may use different text or suppress user disclosure.
- Obtain names from the authorized passive-recon workflow rather than inventing a large guess list. The quality of candidates matters more than the size of the list.
- Each loop iteration opens a new TCP connection in the demonstrated pattern. A timeout prevents a stalled host from hanging the loop; it does not make high-volume probing appropriate.

## Exam workflow

1. Confirm TCP/25 is open and manually test `VRFY` as in [PWK 43 — SMTP Enumeration](043%20-%20SMTP%20Enumeration%20—%20OSCP%20Study%20Summary.md). Continue only if this is in scope and the server differentiates responses.
2. Put a small, engagement-derived candidate list in `users.txt`, one name per line:

   ```text
   bob
   administrator
   ```

Replace these demonstration entries with names gathered during authorized passive enumeration.
3. Run the bounded loop below against the in-scope server. Review the complete response for every printed match and compare with the known-negative behavior.
4. Record disclosed names as leads, not credentials. Stop on connection errors, rate-limiting, or any assessment restriction; do not expand into password guessing.

## Commands
**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

This reproduces the lesson’s `VRFY`-then-filter workflow with a per-connection timeout. Replace the documentation-range IP with the authorized SMTP host, and populate `users.txt` only with engagement-derived candidates. Confirm automation is allowed before running it.

```bash
while IFS= read -r user; do
  response=$(printf 'VRFY %s\r\n' "$user" | nc -n -w 2 192.0.2.20 25 2>/dev/null)
  printf '%s\n' "$response" | grep '^250 ' && printf 'Candidate: %s\n' "$user"
done < users.txt
```

`printf` supplies the SMTP `VRFY` line ending; `nc -n -w 2` skips DNS and bounds the connection; `grep '^250 '` selects positive-code replies. This is SMTP account enumeration, so run only on an authorized target and within the stated assessment rules.


## References

- [OffSec OSCP+ Body of Knowledge](https://help.offsec.com/hc/en-us/articles/38543335188756-OSCP-Body-of-knowledge)
- [Current OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)

[← SMTP Enumeration](043%20-%20SMTP%20Enumeration%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Python Port →](045%20-%20Python%20Port%20%E2%80%94%20OSCP%20Study%20Summary.md)
