---
title: "Antivirus Avoidance — Detection Testing and Limits"
clip: pwk-130
tags:
  - oscp/pwk-video
  - oscp/antivirus-avoidance
---
# Antivirus Avoidance — Detection Testing and Limits

[← Metasploit: Windows Session Privileges and UAC](129%20-%20Metasploit%20Framework%20%E2%80%94%20Windows%20Session%20Privileges%20and%20UAC.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Antivirus: Packing and Crypter Detection Results →](131%20-%20Antivirus%20Avoidance%20%E2%80%94%20Packing%20and%20Crypter%20Detection%20Results.md)

**Search tags:** #oscp/clip/pwk-130 #oscp/bok/antivirus-evasion #oscp/antivirus-avoidance

## Contents

- [Summary](#summary)
- [Interpretation](#interpretation)
- [Exam workflow](#exam-workflow)
- [Commands](#commands)
- [References](#references)

## Summary

- Detection depends on signatures, static properties, behavior, and the scanner/version. A file can be detected even after encoding or string changes; changing bytes is not reliable avoidance.
- The clip's historical VirusTotal comparison found 33/48 detections for a raw payload, little change after nine Shikata Ga Nai encoding passes, and 27/48 after embedding. These counts describe one old file and scanner snapshot, not current products or a reliable bypass technique.
- Public multi-engine upload can disclose a sample to third parties. Use only an approved, non-sensitive test sample and an authorized scanning process.
- Lower detection count does not mean benign, safe, or permitted. This is a detection-testing lesson; follow the current exam rules rather than attempting to evade controls.

## Interpretation

- Compare the same sample versions and record file hash, scanner, scan date, and detection count; otherwise the results are not comparable.
- A static scan is only one test. It does not establish runtime behavior, detection by endpoint monitoring, or safety.
- Avoid uploading private assessment/client files to public services; prefer an approved isolated lab scanner.

## Exam workflow

1. Confirm the sample is a benign/authorized lab artifact and that the chosen scanner is approved for it.
2. Record the sample's SHA-256, file type, scanner/source, and date before scanning.
3. Compare reports only for the same artifact hash; interpret detection count as a time-specific result, not proof of evasion or safety.
4. Do not upload private or client material to public scanners without explicit authorization; use the approved internal process instead.
5. Make no operational or exam decision from a low detection count; obey the current Exam Guide and target controls.

## Commands
**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

The video uses obsolete `msfpayload`/`msfencode` evasion steps and public VirusTotal uploads; those commands are not reproduced. For a defensive lab, record a sample's file identity before sending it to an approved scanner:

```bash
file ./authorized-sample.bin
sha256sum ./authorized-sample.bin
```

Do not upload client or private assessment samples to public services without explicit authorization. A hash and scan report document one sample at one time; they do not show that it is safe or undetected elsewhere.


## References

- [Current OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)

[← Metasploit: Windows Session Privileges and UAC](129%20-%20Metasploit%20Framework%20%E2%80%94%20Windows%20Session%20Privileges%20and%20UAC.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Antivirus: Packing and Crypter Detection Results →](131%20-%20Antivirus%20Avoidance%20%E2%80%94%20Packing%20and%20Crypter%20Detection%20Results.md)
