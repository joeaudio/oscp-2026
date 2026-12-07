---
title: "OS Discovery — OSCP Study Summary"
clip: pwk-037
tags:
  - oscp/pwk-video
  - oscp/os-discovery
---
# OS Discovery — OSCP Study Summary

[← Network Sweeping](036%20-%20Network%20Sweeping%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [NSE Scripts →](038%20-%20NSE%20Scripts%20%E2%80%94%20OSCP%20Study%20Summary.md)

**Search tags:** #oscp/clip/pwk-037 #oscp/bok/information-gathering/active #oscp/os-discovery

## Contents

- [Summary](#summary)
- [Interpretation](#interpretation)
- [Exam workflow](#exam-workflow)
- [Commands](#commands)
- [References](#references)

## Summary

- The clip compares `-A` output with a basic scan: version and SMB scripts reveal service, OS, computer, and domain clues, while OS fingerprinting itself fails to identify the exact OS; the broad scan costs about 90 seconds and 100 KB in that lab.
- A port's familiar number does not establish which application is listening. Verify with service probes and direct interaction.
- Compare the extra information from `-A` with its time and traffic cost; choose the narrowest probe that answers the next service question. See [PWK 29 — Port Scanning](029%20-%20Port%20Scanning%20—%20OSCP%20Study%20Summary.md).
- `-sV` probes for service/version information; `-O` estimates OS from network-stack behavior and may be inconclusive. SMB/NSE output can provide stronger host/domain clues when SMB is exposed.
- `-A` bundles OS detection, version detection, default scripts, and traceroute; it is broader and can take longer/create more traffic. Use it only when the extra checks answer a real question.

## Interpretation

- A port number is only a convention; `-sV` can identify the service actually responding.
- OS detection (`-O`) is a fingerprint estimate, not a definitive inventory. The lab could not identify an exact OS by fingerprinting, while SMB scripts returned OS/computer/domain clues.
- In the course lab, `-A` took about 90 seconds and sent about 100 KB, more than twice the baseline scan's traffic. These measurements are environment-specific; consider the cost before using this broad option.
- Prefer `-sV` on discovered ports; add `-O` or selected scripts only when needed. `-A` combines several checks and should not be the default for every host.

## Exam workflow

1. **Start with ports found in the initial scan.** Probe only those ports for service versions:

   ```bash
   nmap -sV --version-light -n -p 21,53,445 -T3 --reason -oA scans/services 192.0.2.10
   ```

Replace the ports and target with authorized results. `-sV` identifies service/version, `--version-light` uses fewer probes, `-n` skips DNS, and `-oA` saves output.

2. **Request an OS estimate only when useful:**

   ```bash
   sudo nmap -O -n -p 21,53,445 -T3 -oA scans/os-fingerprint 192.0.2.10
   ```

`-O` uses network fingerprinting and may return an uncertain guess or no match. It is not definitive.

3. **Use `-A` selectively, not as the default:**

   ```bash
   sudo nmap -A -n -p 21,53,445 -T3 -oA scans/aggressive 192.0.2.10
   ```

`-A` enables OS detection, version detection, default NSE scripts, and traceroute. Review the traffic/time and output; scripts do not prove a vulnerability.

4. **Follow the service evidence.** If SMB is open, use SMB-specific enumeration; otherwise select the protocol-specific topic. Record confirmed facts and uncertain fingerprints separately.

## Commands
**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

The clip compares broad `-A` output with service/OS probes. These staged commands narrow checks to discovered ports; replace example values with in-scope findings.

### Service/version detection

```bash
nmap -sV --version-light -n -p 21,53,445 -T3 --reason -oA scans/services 192.0.2.10
```

`-sV` probes services; `--version-light` reduces probe intensity; `-p` limits the check to discovered ports. A banner/version is a lead to verify.

### OS fingerprint

```bash
nmap -O -n -p 21,53,445 -T3 -oA scans/os-fingerprint 192.0.2.10
```

`-O` estimates the OS from packet responses and may be inconclusive. The lab example did not identify the exact OS through fingerprinting.

### Broad profile only when justified

```bash
sudo nmap -A -n -p 21,53,445 -T3 -oA scans/aggressive 192.0.2.10
```

`-A` combines OS detection, version detection, default scripts, and traceroute. It took about 90 seconds/~100 KB in the source lab; measure your own impact and prefer narrower probes where possible.


## References

- [BOK active information-gathering objective](https://help.offsec.com/hc/en-us/articles/38543335188756-OSCP-Body-of-knowledge)
- [Nmap reference](https://nmap.org/book/man.html)
- [Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)
- [Nmap version detection](https://nmap.org/book/man-version-detection.html)
- [Current OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)

[← Network Sweeping](036%20-%20Network%20Sweeping%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [NSE Scripts →](038%20-%20NSE%20Scripts%20%E2%80%94%20OSCP%20Study%20Summary.md)
