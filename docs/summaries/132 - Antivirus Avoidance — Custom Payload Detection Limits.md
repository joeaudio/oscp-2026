---
title: "Antivirus Avoidance — Custom Payload Detection Limits"
clip: pwk-132
tags:
  - oscp/pwk-video
  - oscp/custom-tools
---
# Antivirus Avoidance — Custom Payload Detection Limits

[← Antivirus: Packing and Crypter Detection Results](131%20-%20Antivirus%20Avoidance%20%E2%80%94%20Packing%20and%20Crypter%20Detection%20Results.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Scope and Initial Reconnaissance →](133%20-%20Simulated%20Pentest%20%E2%80%94%20Scope%20and%20Initial%20Reconnaissance.md)

**Search tags:** #oscp/clip/pwk-132 #oscp/bok/antivirus-evasion #oscp/custom-tools

## Contents

- [Summary](#summary)
- [Interpretation](#interpretation)
- [Exam workflow](#exam-workflow)
- [Commands](#commands)
- [References](#references)

## Summary

- A low signature count for unfamiliar code is not proof of safety or durable undetectability; vendors update signatures and behavioral detection can identify runtime activity.
- The clip reports historical results for a compiled reverse-shell sample (1/47) and a Python bind-shell program accepting commands on TCP/444. These figures are specific to those samples and that scanner snapshot.
- A network command shell creates high-impact remote access. Do not deploy such code outside a controlled environment with explicit authorization.
- Public scanning may disclose samples. Use an approved isolated scanner and record file hash, scanner, and date.

## Interpretation

- Obscure/custom code can initially lack a signature, then become detectable; static scan results do not measure all endpoint controls or runtime behavior.
- Defensive testing should separately assess file identity, network behavior, process behavior, and cleanup in an isolated lab.

## Exam workflow

1. Use only a benign, authorized sample in an isolated lab; do not compile or run a remote command shell on a real system.
2. Record file type, SHA-256, scanner/provider, date, and result. Do not compare counts across different file hashes as if only one variable changed.
3. If assessing defenses, review network/process telemetry and cleanup in the lab as well as static scanning.
4. Do not upload client/private files to public scanners without explicit approval; do not use scanner results to justify evasion.

## Commands
**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

The clip's reverse-shell and command-execution bind-shell code is not reproduced; it opens remote command execution and is not an exam command. For defensive identification of an approved sample:

```bash
file ./authorized-sample.exe
sha256sum ./authorized-sample.exe
```

Analyze only in an isolated, approved lab. A low scanner count does not establish safety; do not upload private files publicly without explicit authorization.


## References

- [Current OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)

[← Antivirus: Packing and Crypter Detection Results](131%20-%20Antivirus%20Avoidance%20%E2%80%94%20Packing%20and%20Crypter%20Detection%20Results.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Scope and Initial Reconnaissance →](133%20-%20Simulated%20Pentest%20%E2%80%94%20Scope%20and%20Initial%20Reconnaissance.md)
