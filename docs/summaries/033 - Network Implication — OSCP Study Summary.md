---
title: "Network Implication — OSCP Study Summary"
clip: pwk-033
tags:
  - oscp/pwk-video
  - oscp/network-implication
---
# Network Implication — OSCP Study Summary

[← UDP Scan](032%20-%20UDP%20Scan%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Nmap →](034%20-%20Nmap%20%E2%80%94%20OSCP%20Study%20Summary.md)

**Search tags:** #oscp/clip/pwk-033 #oscp/bok/information-gathering/active #oscp/network-implication

## Contents

- [Summary](#summary)
- [Interpretation](#interpretation)
- [Exam workflow](#exam-workflow)
- [Commands](#commands)
- [References](#references)

## Summary

- Before scanning, verify the actual subnet mask and route: the instructor's mistaken subnet assumption sent a local scan through a remote uplink and overwhelmed it.
- Check the assigned subnet mask and route before selecting a range; an incorrect prefix can send probes through an unintended uplink and overload infrastructure.
- Keep the first scan narrow and moderate, then expand only when the question and results justify it. Record command, target, rate/timing choices, and observed effect.
- Traffic accountability is part of the assessment: monitor the route and stop if the scan causes unexpected load or reaches outside scope.

## Interpretation

- `ip -br address` shows local interface addresses/prefixes; `ip route get` shows the interface and next hop Kali will use for a target. Check both before scanning a subnet.
- A subnet mask determines which addresses are considered local; a wrong range may route traffic through a remote gateway. Verify the exact CIDR against scope instead of inferring it from one interface address.
- A rate cap does not make an out-of-scope scan safe. Target selection and scope come first; use conservative timing and a small port/host set to limit traffic.

## Exam workflow

1. **Check the local interface and route to the assigned target:**

   ```bash
   ip -br address
   ip route get 192.0.2.10
   ```

Replace the documentation IP with the assigned host. Confirm the expected interface/source address and next hop; do not derive a scan range from an unverified subnet mask.

2. **Start with a small, relevant port set and moderate timing:**

   ```bash
   mkdir -p scans
   nmap -sT -n -p 22,80,443 -T2 --reason -oA scans/low-impact 192.0.2.10
   ```

Replace ports/host with in-scope values. `-sT` connects normally, `-n` skips DNS, `-p` bounds the probe set, `-T2` uses slower timing, and `-oA` saves results.

3. **Review route and impact while scanning.** If traffic follows an unexpected interface or the network shows stress, stop and re-check scope, CIDR, and route before resuming.

4. **Expand only when justified.** Use initial results to target additional ports/hosts within scope; document the reason and the scan evidence.

## Commands
**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

The clip gives no scan command; it warns that an incorrect subnet assumption can send traffic through an overloaded uplink. These checks and the narrow scan are supplemental examples for an authorized assessment.

### Verify interface and route

```bash
ip -br address
ip route get 192.0.2.10
```

Replace the documentation target with an assigned host. Confirm the interface/prefix and the route's device, source address, and gateway before choosing any scan range.

### Narrow, slower scan

```bash
mkdir -p scans
nmap -sT -n -p 22,80,443 -T2 --reason -oA scans/low-impact 192.0.2.10
```

Replace host and ports with authorized values. `-T2` reduces probe pace; the narrow `-p` list limits traffic; `-oA` preserves evidence. Do not use a rate cap as a substitute for verifying scope and route.


## References

- [OffSec OSCP+ Body of Knowledge](https://help.offsec.com/hc/en-us/articles/38543335188756-OSCP-Body-of-knowledge)
- [Nmap route and scan timing manual](https://nmap.org/book/man-performance.html)
- [Current OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)

[← UDP Scan](032%20-%20UDP%20Scan%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Nmap →](034%20-%20Nmap%20%E2%80%94%20OSCP%20Study%20Summary.md)
