# windows-native

[← Prev: powershell](../powershell/01-tool-notes.md) · [↑ Windows post-access](../README.md) · [All tool categories](../../README.md) · [Next: winpeas →](../winpeas/01-tool-notes.md)

Category: windows-post

MANPAGE: NONE

Manual lookup: no local man page is expected; inspect the installed --help and the upstream documentation below.

Upstream documentation: [https://learn.microsoft.com/windows-server/administration/windows-commands/windows-commands](https://learn.microsoft.com/windows-server/administration/windows-commands/windows-commands)

Canonical workflow: see [the command index](../../../04-command-index.md) and its stage sheet. Set TARGET, HOSTDIR, and other values from the in-scope host first.

## Common examples

```powershell
# Confirm current user and enabled groups/privileges.
whoami /all
# Record host addresses, DNS, and routes for context.
ipconfig /all
# Review scheduled tasks for unusual scripts or writable task paths.
schtasks /query /fo LIST /v
# Inspect permissions on one specific service/script path discovered in evidence.
icacls "C:\path\to\candidate"
# List saved credential target names; do not expose or copy secrets.
cmdkey /list
```

Record timestamp, exact command, output path, relevant result, and next check in the host stage notes. Keep secrets and raw target data private.

[← Prev: powershell](../powershell/01-tool-notes.md) · [↑ Windows post-access](../README.md) · [All tool categories](../../README.md) · [Next: winpeas →](../winpeas/01-tool-notes.md)
