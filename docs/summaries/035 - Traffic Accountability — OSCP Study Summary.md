---
title: "Traffic Accountability — OSCP Study Summary"
clip: pwk-035
tags:
  - oscp/pwk-video
  - oscp/traffic-accountability
---
# Traffic Accountability — OSCP Study Summary

[← Nmap](034%20-%20Nmap%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Network Sweeping →](036%20-%20Network%20Sweeping%20%E2%80%94%20OSCP%20Study%20Summary.md)

**Search tags:** #oscp/clip/pwk-035 #oscp/bok/information-gathering/active #oscp/traffic-accountability

## Contents

- [Summary](#summary)
- [Interpretation](#interpretation)
- [Exam workflow](#exam-workflow)
- [Commands](#commands)
- [References](#references)

## Summary

- Measure a default top-1000 TCP scan on one lab host, then compare its traffic and elapsed time with the additional cost of a full TCP scan.
- A quick default scan can miss uncommon ports, but a full scan of many hosts may be costly across a slow uplink. Check route and scope before widening.
- The course measured about 46 KB and 9.5 seconds for one lab host's top-1000 TCP scan. A rough linear estimate is `46 KB × 65,535 ÷ 1,000 ≈ 3,015 KB` (~3 MB) for all TCP ports on one host, and `3,015 KB × 254 ≈ 766 MB` (~0.77 GB) for 254 hosts. This assumes equal per-port cost; real traffic and time vary with retries, replies, and routing, so measure actual results rather than treating the estimate as a guarantee.
- Record the actual scan time and traffic in your environment. Reuse the [PWK 29 port-scanning workflow](029%20-%20Port%20Scanning%20—%20OSCP%20Study%20Summary.md) to choose the next port set.

## Interpretation

- Use a common-port scan as a first pass, then scan all TCP ports on hosts that justify the extra time and traffic.
- A single-host traffic measurement does not scale reliably to a subnet: retries, service responses, packet size, routing, and filtering change the volume.
- Record the actual scan time and traffic in your environment. Reuse the [PWK 29 port-scanning workflow](029%20-%20Port%20Scanning%20—%20OSCP%20Study%20Summary.md) to choose the next port set.

## Exam workflow

1. **Confirm route and scope** before scanning; use `ip route get 192.0.2.10` to confirm the path to an assigned host.
2. **Measure a single-host common-port baseline:**

   ```bash
   mkdir -p scans
   nmap -sS -n --top-ports 1000 -T3 --reason -oA scans/tcp-common 192.0.2.10
   ```

Replace the documentation IP with the assigned target. Record elapsed time and traffic in your environment. The video measured about 46 KB and 9.5 seconds in its own lab; your result will differ.

3. **Expand only when coverage justifies the cost:**

   ```bash
   nmap -sS -Pn -n -p- -T3 --reason -oA scans/tcp-all 192.0.2.10
   ```

`-p-` checks all TCP ports and takes more time/probes. `-Pn` skips host discovery for the known in-scope host.

4. **Compare results and choose targeted service checks.** New open ports may warrant service detection; do not assume traffic scales linearly from the clip's measurement.

## Commands
**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

The clip runs a default Nmap scan against one lab host. These staged examples make the time/traffic trade-off explicit; all targets must be in scope.

### Common TCP baseline

```bash
nmap -sS -n --top-ports 1000 -T3 --reason -oA scans/tcp-common 192.0.2.10
```

The clip's measured 46 KB and about 9.5 seconds are lab-specific. `-oA` saves results; `-T3` uses moderate timing.

### Full TCP coverage when justified

```bash
nmap -sS -Pn -n -p- -T3 --reason -oA scans/tcp-all 192.0.2.10
```

Replace the documentation IP with the authorized host. `-p-` scans ports 1–65535; expect additional time and traffic. `-Pn` is for a known in-scope host when discovery probes are unnecessary or filtered.


## References

- [OffSec OSCP+ Body of Knowledge](https://help.offsec.com/hc/en-us/articles/38543335188756-OSCP-Body-of-knowledge)
- [Nmap port selection](https://nmap.org/book/man-port-specification.html)
- [Nmap performance reference](https://nmap.org/book/man-performance.html)
- [Current OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)

[← Nmap](034%20-%20Nmap%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Network Sweeping →](036%20-%20Network%20Sweeping%20%E2%80%94%20OSCP%20Study%20Summary.md)
