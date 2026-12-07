# powershell

[↑ Windows post-access](../README.md) · [All tool categories](../../README.md) · [Next: windows-native →](../windows-native/01-tool-notes.md)

Category: windows-post

MANPAGE: NONE

Manual lookup: no local man page is expected; inspect the installed --help and the upstream documentation below.

Upstream documentation: [https://learn.microsoft.com/powershell/](https://learn.microsoft.com/powershell/)

Canonical workflow: see [the command index](../../../04-command-index.md) and its stage sheet. Set TARGET, HOSTDIR, and other values from the in-scope host first.

## Common examples

```powershell
# Record a precise timestamp from the remote host.
Get-Date -Format o
# Identify the current user and token/group privileges.
whoami /all
# List running services as local-enumeration leads.
Get-Service | Where-Object Status -eq 'Running'
# Show service executable paths and run-as accounts for focused permission checks.
Get-CimInstance Win32_Service | Select-Object Name,StartName,State,PathName
```

Record timestamp, exact command, output path, relevant result, and next check in the host stage notes. Keep secrets and raw target data private.

[↑ Windows post-access](../README.md) · [All tool categories](../../README.md) · [Next: windows-native →](../windows-native/01-tool-notes.md)
