---
title: "Antivirus Avoidance — Packing and Crypter Detection Results"
clip: pwk-131
tags:
  - oscp/pwk-video
  - oscp/packers-and-crypters
---
# Antivirus Avoidance — Packing and Crypter Detection Results

[← Antivirus: Detection Testing and Limits](130%20-%20Antivirus%20Avoidance%20%E2%80%94%20Detection%20Testing%20and%20Limits.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Antivirus: Custom Payload Detection Limits →](132%20-%20Antivirus%20Avoidance%20%E2%80%94%20Custom%20Payload%20Detection%20Limits.md)

**Search tags:** #oscp/clip/pwk-131 #oscp/bok/antivirus-evasion #oscp/packers-and-crypters

## Contents

- [Summary](#summary)
- [Interpretation](#interpretation)
- [Exam workflow](#exam-workflow)
- [Commands](#commands)
- [References](#references)

## Summary

- Packing/encryption can alter static file characteristics, but does not make a payload benign or reliably undetectable; runtime and behavioral controls can still identify it.
- The course compiles Hyperion, applies it to a Meterpreter binary, and reports 16/48 VirusTotal detections. This is a historical result for one file and scanner snapshot, not a current evasion rate.
- Public scanning can expose uploaded samples to third parties. Use only a non-sensitive, explicitly approved lab sample and scanner.
- Treat the exercise as defensive detection analysis; do not use packing to evade controls in an assessment or exam.

## Interpretation

- Record sample hash, file type, scanner/date, and detection count so the comparison is reproducible.
- A lower static detection count does not establish benign behavior, execution success, or coverage against another product.

## Exam workflow

1. Confirm the file is an approved controlled sample and will not disclose assessment data to a public service.
2. Record its SHA-256 and file type before scanning; save scanner name and date with the result.
3. Compare only reports for the same file hash. Treat differences as scanner/time-specific observations.
4. For defensive validation, use approved isolated runtime analysis as well as static scanning; a clean static result is not a safety verdict.
5. Do not apply crypters to evade endpoint controls or infer exam permission from the course demonstration.

## Commands
**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

The video demonstrates a crypter workflow; operational packing/evasion commands are not included. For defensive file identification in an approved lab:

```bash
file ./authorized-sample.exe
sha256sum ./authorized-sample.exe
```

Record the exact hash with a dated report from an approved scanner. Do not upload private samples publicly; a lower detection count does not prove safety or exam permission.


## References

- [Current OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)

[← Antivirus: Detection Testing and Limits](130%20-%20Antivirus%20Avoidance%20%E2%80%94%20Detection%20Testing%20and%20Limits.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Antivirus: Custom Payload Detection Limits →](132%20-%20Antivirus%20Avoidance%20%E2%80%94%20Custom%20Payload%20Detection%20Limits.md)
