# Impacket dcomexec

[← Prev: evil-winrm](../evil-winrm/01-tool-notes.md) · [↑ Active Directory](../README.md) · [All tool categories](../../README.md) · [Next: impacket-GetNPUsers →](../impacket-GetNPUsers/01-tool-notes.md)

Category: ad / remote execution

MANPAGE: NONE

Manual lookup: `impacket-dcomexec -h`.

Upstream documentation: [Fortra Impacket](https://github.com/fortra/impacket); local source: the installed `dcomexec.py` package entry point.

Canonical workflow: [AD stage sheet](../../../stages/06-active-directory-and-transitions.md). Use one assigned host only after DCOM/RPC and credential evidence support the test.

## Common examples

```bash
# Read the installed DCOM object and authentication options.
impacket-dcomexec -h
# Open a semi-interactive DCOM shell on one assigned host; omitted password prompts locally.
impacket-dcomexec "$DOMAIN/$USER@$TARGET"
# Select one DCOM object only when evidence/target behavior supports it.
impacket-dcomexec -object MMC20 "$DOMAIN/$USER@$TARGET"
```

DCOM is useful as a narrowly selected lateral-movement transport when the account has the required rights and the relevant RPC path is reachable. A working session is not proof of privilege escalation. Do not cycle through objects or hosts without new evidence; record the exact object, identity, host, result, and next check.

[← Prev: evil-winrm](../evil-winrm/01-tool-notes.md) · [↑ Active Directory](../README.md) · [All tool categories](../../README.md) · [Next: impacket-GetNPUsers →](../impacket-GetNPUsers/01-tool-notes.md)
