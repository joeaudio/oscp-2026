# evil-winrm

[← Prev: crackmapexec](../crackmapexec/01-tool-notes.md) · [↑ Active Directory](../README.md) · [All tool categories](../../README.md) · [Next: impacket-dcomexec →](../impacket-dcomexec/01-tool-notes.md)

Category: ad

MANPAGE: NONE

Manual lookup: no local man page is expected; inspect the installed --help and the upstream documentation below.

Upstream documentation: [https://github.com/Hackplayers/evil-winrm](https://github.com/Hackplayers/evil-winrm)

Canonical workflow: see [the command index](../../../04-command-index.md) and its stage sheet. Set TARGET, HOSTDIR, and other values from the in-scope host first.

## Common examples

```bash
# Check the installed release and options.
evil-winrm -h
# Use one known account on one confirmed WinRM host.
read -r -s -p 'Known password: ' PASS; printf '\n'
# Open one interactive WinRM session with a known credential; see the process-list warning below.
evil-winrm -i "$TARGET" -u "$USER" -p "$PASS"
# Clear the shell variable after the interactive session; it was still visible in process arguments while connected.
unset PASS
```

`-p` is a process argument while the client runs, even when the shell variable was read silently. Use only on your private Kali box. Inside the shell, start with `whoami /all`, `hostname`, `ipconfig`, and `Get-ChildItem`; record relevant results in private Windows notes. If login fails, verify WinRM was observed, the account is correct, and the credential was tested once; then move on.

[← Prev: crackmapexec](../crackmapexec/01-tool-notes.md) · [↑ Active Directory](../README.md) · [All tool categories](../../README.md) · [Next: impacket-dcomexec →](../impacket-dcomexec/01-tool-notes.md)
