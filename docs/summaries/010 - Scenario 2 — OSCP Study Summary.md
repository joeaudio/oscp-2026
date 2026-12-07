---
title: "Scenario 2 — OSCP Study Summary"
clip: pwk-010
tags:
  - oscp/pwk-video
  - oscp/scenario-2
---
# Scenario 2 — OSCP Study Summary

[← Scenario 1](009%20-%20Scenario%201%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Kali Fundamentals →](011%20-%20Kali%20Fundamentals%20%E2%80%94%20Essential%20Tools.md)

**Search tags:** #oscp/clip/pwk-010 #oscp/scenario-2

## Contents

- [Summary](#summary)
- [Interpretation](#interpretation)
- [Exam workflow](#exam-workflow)
- [Commands](#commands)
- [References](#references)

## Summary

- Build a Bash loop that generates addresses, tests each with one bounded ICMP echo request, filters successful replies, and backgrounds probes to reduce elapsed time. A reply confirms only that ICMP answered; silence does not establish that a host is absent.
- Validate generated addresses before probing. Background execution changes output order and can create excessive concurrent traffic if the range is large.
- Use host discovery as an initial clue; follow it with scoped TCP/UDP service enumeration because ICMP does not reveal open ports.

## Interpretation

- An ICMP echo reply confirms that an address answered this probe at this time. Silence may mean filtering, loss, or an offline host; it does not establish that the host is absent.
- The one-ping limit (`-c 1`) bounds each request. Sequential checks are slower; backgrounding with `&` reduces elapsed time but makes output order unpredictable and can create many concurrent probes.
- The clip's text filter recognizes Linux ping output (`bytes from`); output wording can differ by platform. Use Nmap's host-discovery mode for current, scoped exam work rather than assuming this custom Bash parser is portable.

## Exam workflow

1. **Confirm the in-scope range.** The clip's `192.0.2.8–254` values belong to its historical lab. Do not reuse them; substitute only an explicitly authorized subnet.
2. **For exam host discovery, prefer a scoped Nmap check:**

   ```bash
   nmap -sn -n -T3 -oA scans/hosts 192.0.2.0/24
   ```

Replace the documentation range with the assigned range. `-sn` performs host discovery without a port scan, `-n` skips name lookups, `-T3` uses a moderate timing template, and `-oA` saves results in three formats. Review responsive hosts, but do not treat nonresponse as proof a host is down.

3. **Study the Bash loop only in the authorized lab.** First print the generated IPs, then run one bounded ping per address; the source helper is available in the linked lesson. This demonstrates loops and output filtering, not a preferred exam scanner.
4. **Follow discovery with service enumeration.** A responding host does not reveal its open ports; scan only the in-scope addresses with the relevant Nmap workflow and save the results.

## Commands
**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

### Current scoped host-discovery example

```bash
mkdir -p scans
nmap -sn -n -T3 -oA scans/hosts 192.0.2.0/24
```

Replace the documentation range with an assigned, in-scope subnet. `-sn` discovers hosts without scanning ports, `-n` disables DNS lookups, `-T3` uses moderate timing, and `-oA` saves normal, grepable, and XML output. Nmap is named in the current Exam Guide; keep the scan inside the assigned scope.

### One-address ICMP check

```bash
ping -c 1 -W 1 192.0.2.10
```

`-c 1` sends one echo request and `-W 1` limits the response wait to one second on Linux iputils. A reply confirms only that ICMP response; no reply is inconclusive.

### Reproduce the course ping-sweep helper (authorized lab only)

```bash
bash ping-sweep.sh 192.0.2 10 12
```

This invokes the linked helper for `192.0.2.10` through `.12`; replace the reserved prefix with an explicitly authorized lab prefix. It uses `seq`, `ping -c 1 -W 1`, filters Linux `bytes from` output with `awk`, backgrounds each probe, and waits for them all. Results may arrive out of order; nonresponses are omitted and do not prove hosts are down. Keep the range small to avoid a burst of probes.


## References

- Course ping-sweep script
- [OffSec Authoritative References List](https://help.offsec.com/hc/en-us/articles/37192004980628-Authoritative-References-List-OSCP)
- [OffSec OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)
- [Current OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)

[← Scenario 1](009%20-%20Scenario%201%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Kali Fundamentals →](011%20-%20Kali%20Fundamentals%20%E2%80%94%20Essential%20Tools.md)
