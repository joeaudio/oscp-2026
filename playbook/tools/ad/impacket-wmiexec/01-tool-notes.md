# Impacket wmiexec

[← Prev: impacket-smbexec](../impacket-smbexec/01-tool-notes.md) · [↑ Active Directory](../README.md) · [All tool categories](../../README.md) · [Next: mimikatz →](../mimikatz/01-tool-notes.md)

Category: ad / remote execution

MANPAGE: NONE

Manual lookup: `impacket-wmiexec -h`.

Upstream documentation: [Fortra Impacket](https://github.com/fortra/impacket); local source: the installed `wmiexec.py` package entry point.

Canonical workflow: [AD stage sheet](../../../stages/06-active-directory-and-transitions.md). Use one control-panel-assigned target and a known credential/hash supported by evidence.

## Common examples

```bash
# Check this installed Impacket release before relying on syntax.
impacket-wmiexec -h
# Open a semi-interactive WMI shell on one assigned host; omitted password prompts locally.
impacket-wmiexec "$DOMAIN/$USER@$TARGET"
# Send one harmless identity query to that same host and return the output.
impacket-wmiexec "$DOMAIN/$USER@$TARGET" 'whoami /all'
# Use one NT hash already obtained in scope; the hash is exposed in process arguments.
read -r -s -p 'Captured NT hash: ' NT_HASH; printf '\n'
impacket-wmiexec -hashes ":$NT_HASH" "$DOMAIN/$USER@$TARGET"
unset NT_HASH
```

WMI is useful when TCP/135 and the required RPC/SMB path are observed and the account has the needed remote rights. It avoids placing a password in the command line when the tool prompts. A successful shell proves remote command access as that account; it does not prove local Administrator or the target objective. Verify with `whoami /all`, `hostname`, and the assigned proof requirements.

The hash example places a secret in process arguments. Use it only on your private Kali machine, with the transcript stopped, and only for one evidence-backed in-scope host. Do not turn it into a host or credential list.

[← Prev: impacket-smbexec](../impacket-smbexec/01-tool-notes.md) · [↑ Active Directory](../README.md) · [All tool categories](../../README.md) · [Next: mimikatz →](../mimikatz/01-tool-notes.md)
