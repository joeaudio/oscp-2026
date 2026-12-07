# WinPEAS

[← Prev: windows-native](../windows-native/01-tool-notes.md) · [↑ Windows post-access](../README.md) · [All tool categories](../../README.md)

Category: windows-post

MANPAGE: NONE

Manual lookup: executable; inspect local release notes and `--help` behavior before running.

Upstream documentation: [https://github.com/peass-ng/PEASS-ng/tree/master/winPEAS](https://github.com/peass-ng/PEASS-ng/tree/master/winPEAS)

Exam status: not listed by the OffSec FAQ. Check exact binary behavior and current rules before use; manual checks in [the Windows sheet](../../../stages/05-windows-enumeration-and-escalation.md) are the default. Do not download binaries from a target or the Internet during the exam.

## Private lab examples

```powershell
# Identify the binary and record its hash before lab use.
Get-Item .\winPEASx64.exe | Select-Object Name,Length,LastWriteTime
# Record the file checksum so the lab output can be tied to this exact binary.
Get-FileHash .\winPEASx64.exe -Algorithm SHA256
# Review release-specific help before execution.
.\winPEASx64.exe --help
# Save output in the private host workspace.
.\winPEASx64.exe | Tee-Object -FilePath .\winpeas.txt
# Filter saved output for common local privilege leads, then validate them manually.
Select-String -Path .\winpeas.txt -Pattern 'Unquoted|Writable|AlwaysInstallElevated|SeImpersonate'
```

This can expose usernames, service paths, registry data, and other sensitive state. Keep output private and validate each lead manually. Tool output is not proof by itself.

[← Prev: windows-native](../windows-native/01-tool-notes.md) · [↑ Windows post-access](../README.md) · [All tool categories](../../README.md)
