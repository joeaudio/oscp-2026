---
title: "Blind SQL Injection — OSCP Study Summary"
clip: pwk-094
tags:
  - oscp/pwk-video
  - oscp/blind-sql-injection
---
# Blind SQL Injection — OSCP Study Summary

[← Error Based Enum](093%20-%20Error%20Based%20Enum%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Attack Proxies →](095%20-%20Attack%20Proxies%20%E2%80%94%20OSCP%20Study%20Summary.md)

**Search tags:** #oscp/clip/pwk-094 #oscp/bok/sql-injection-attacks #oscp/blind-sql-injection

## Contents

- [Summary](#summary)
- [Interpretation](#interpretation)
- [Exam workflow](#exam-workflow)
- [Commands](#commands)
- [References](#references)

## Summary

- When SQL errors are hidden, compare the same request with true and false predicates; a repeatable page difference suggests the parameter affects the query.
- If content does not differ, compare one conditional `SLEEP(5)` true test with a false case and a normal baseline. Ordinary network/server delay can imitate the pause.
- Stop after enough evidence; repeated delays waste time and add load. Do not use automated SQLi tools in the OSCP exam.
- `LOAD_FILE`, `INTO OUTFILE`, and the later PHP command execution require additional database and OS permissions; they are separate escalation steps, not proof implied by blind SQLi.

## Interpretation

- A quote error is inconclusive when error display is disabled; rely on controlled true/false behavior instead.
- A time delay is useful only when the true predicate pauses and the false predicate returns near baseline. Compare one short request each; normal network jitter can mislead.
- The conditional version test is stronger than an unconditional sleep because it links the delay to a predicate result.
- File read/write and command execution in the final course demo need separate DB/file permissions and should not be conflated with identifying blind SQLi.

## Exam workflow

1. Record one normal response and baseline response time for the authorized parameter.
2. Compare the visible response for the lab’s true and false Boolean conditions below; keep every other request value fixed.
3. If response content is indistinguishable, send one conditional five-second test for a true predicate, then the false counterpart.
4. Compare each result with the baseline. Repeat only if the signal is ambiguous; stop after confirming or rejecting the effect.
5. Record the exact input and timing. Do not infer file access or OS command execution from a Boolean/time-based SQLi result.

## Commands
**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

**MySQL training application only.** These are values for the authorized `id` parameter in the course-style numeric query; adapt only after confirming the query context. Compare one request at a time:

```text
738 AND 1=1
738 AND 1=2
738-IF(MID(@@version,1,1)='5',SLEEP(5),0)
738-IF(MID(@@version,1,1)='4',SLEEP(5),0)
```

The first pair should produce different page behavior if the condition is evaluated; the second pair should delay only for the matching version character. Establish a normal timing baseline first. Do not run repeated delays or proceed to the separate file-write/web-shell demonstration. `sqlmap` is prohibited by the current exam guide.


## References

- [OffSec OSCP+ Body of Knowledge](https://help.offsec.com/hc/en-us/articles/38543335188756-OSCP-Body-of-knowledge)
- [Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)
- [OWASP SQL Injection Testing Guide](https://wstg.owasp.org/stable/4-Web_Application_Security_Testing/07-Input_Validation_Testing/05-Testing_for_SQL_Injection/)
- [Current OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)

[← Error Based Enum](093%20-%20Error%20Based%20Enum%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Attack Proxies →](095%20-%20Attack%20Proxies%20%E2%80%94%20OSCP%20Study%20Summary.md)
