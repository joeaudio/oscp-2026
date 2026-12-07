# Impacket smbexec

[← Prev: impacket-smbclient](../impacket-smbclient/01-tool-notes.md) · [↑ Active Directory](../README.md) · [All tool categories](../../README.md) · [Next: impacket-wmiexec →](../impacket-wmiexec/01-tool-notes.md)

Category: ad / remote execution

MANPAGE: NONE

Manual lookup: `impacket-smbexec -h`.

Upstream documentation: [Fortra Impacket](https://github.com/fortra/impacket); local source: the installed `smbexec.py` package entry point.

Canonical workflow: [AD stage sheet](../../../stages/06-active-directory-and-transitions.md). Use one assigned target, one known identity, and a confirmed SMB service.

## Common examples

```bash
# Check installed options and available execution modes first.
impacket-smbexec -h
# Open a semi-interactive SMB/service-based shell on one assigned host; password prompts locally.
impacket-smbexec "$DOMAIN/$USER@$TARGET"
# Select PowerShell only when the observed target supports it and that shell helps the task.
impacket-smbexec -shell-type powershell "$DOMAIN/$USER@$TARGET"
```

This can provide command access over SMB when the account has suitable remote rights. It uses a service/execution path and may create or transfer artifacts; use it only when a specific objective or confirmed restriction makes it appropriate. Prefer a less state-changing confirmed method when it is enough. Capture identity and host, and inspect only artifacts the tool created.

[← Prev: impacket-smbclient](../impacket-smbclient/01-tool-notes.md) · [↑ Active Directory](../README.md) · [All tool categories](../../README.md) · [Next: impacket-wmiexec →](../impacket-wmiexec/01-tool-notes.md)
