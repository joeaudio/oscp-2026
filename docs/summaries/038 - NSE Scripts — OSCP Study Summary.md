---
title: "NSE Scripts — OSCP Study Summary"
clip: pwk-038
tags:
  - oscp/pwk-video
  - oscp/nse-scripts
---
# NSE Scripts — OSCP Study Summary

[← OS Discovery](037%20-%20OS%20Discovery%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [SMB Enumeration →](039%20-%20SMB%20Enumeration%20%E2%80%94%20OSCP%20Study%20Summary.md)

**Search tags:** #oscp/clip/pwk-038 #oscp/bok/information-gathering/active #oscp/nse-scripts

## Contents

- [Summary](#summary)
- [Interpretation](#interpretation)
- [Exam workflow](#exam-workflow)
- [Commands](#commands)
- [References](#references)

## Summary

- NSE scripts range from service enumeration to brute-force and attack checks; inspect their headers, categories, and usage under `/usr/share/nmap/scripts/` before choosing a script for a known service.
- NSE contains discovery, intrusive, brute-force, and exploit scripts. Read each script's category, arguments, and effects before running it; do not assume `-sC` is always harmless.
- Select one script that answers a specific question about a discovered service, and keep it inside scope. Nmap and its scripting engine are named in OffSec's current Exam Guide.

## Interpretation

- Nmap scripts live under `/usr/share/nmap/scripts/`; their headers and usage sections describe categories, arguments, and behavior.
- `--script-help` inspects script descriptions without running the script. Review source/help before execution and avoid broad categories when a single script answers the question.
- `-sC` runs the default script set; it can include scripts with more impact than simple version probing. Choose specific scripts and assess traffic/state changes first.

## Exam workflow

1. **Find candidate scripts and read their descriptions:**

   ```bash
   ls /usr/share/nmap/scripts/smb-*.nse
   nmap --script-help=smb-protocols
   ```

The first command lists local SMB scripts; `--script-help` describes the selected script without probing a target.

2. **Choose one script for a specific authorized service question.** For example, after confirming TCP/445 is in scope:

   ```bash
   nmap -p 445 --script=smb-protocols -n -oA scans/smb-protocols 192.0.2.10
   ```

Replace the documentation IP with the assigned host. This script enumerates SMB protocol support; it does not prove an SMB vulnerability.

3. **Inspect output and follow the result.** Record protocol/version clues and select the next SMB enumeration step. Do not run brute-force or exploit scripts without explicit authorization and a justified objective.

## Commands
**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

The clip describes NSE categories and inspecting script comments but shows no executable command. Nmap documents these supplemental help and single-script examples; the chosen target must be in scope.

### Inspect a script without running it

```bash
nmap --script-help=smb-protocols
```

### Run one targeted enumeration script

```bash
nmap -p 445 --script=smb-protocols -n --reason -oA scans/smb-protocols 192.0.2.10
```

Replace the documentation IP with an authorized host. `-p 445` limits the target port, `--script` selects only this script, `-n` skips DNS, `--reason` explains port state, and `-oA` saves output. Review the script's behavior and output before drawing conclusions.


## References

- [OffSec OSCP+ Body of Knowledge](https://help.offsec.com/hc/en-us/articles/38543335188756-OSCP-Body-of-knowledge)
- [Nmap NSE reference](https://nmap.org/book/man-nse.html)
- [Current OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)

[← OS Discovery](037%20-%20OS%20Discovery%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [SMB Enumeration →](039%20-%20SMB%20Enumeration%20%E2%80%94%20OSCP%20Study%20Summary.md)
